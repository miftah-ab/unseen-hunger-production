#!/usr/bin/env python3
"""Verify final MP4 metadata and decode the complete file with ffprobe/ffmpeg."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Optional


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_rate(value: str) -> Optional[float]:
    try:
        numerator, denominator = value.split("/", 1)
        denominator_value = float(denominator)
        if denominator_value == 0:
            return None
        return float(numerator) / denominator_value
    except (ValueError, AttributeError):
        return None


def verify_media(path: Path, width: int = 1080, height: int = 1920,
                 fps: float = 30.0, video_codec: str = "h264",
                 audio_codec: str = "aac", require_audio: bool = False,
                 voiceover: Optional[Path] = None, metadata_only: bool = False,
                 expected_duration: Optional[float] = None, duration_tolerance: float = 0.25) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    path = path.expanduser()
    result = {"ok": False, "file": str(path), "errors": errors, "warnings": warnings}

    if not path.is_file():
        errors.append(f"File does not exist: {path}")
        return result
    size = path.stat().st_size
    result["size_bytes"] = size
    if size == 0:
        errors.append("File is empty")
        return result
    if path.suffix.lower() != ".mp4":
        errors.append(f"Expected .mp4 output, got {path.suffix or 'no extension'}")

    if voiceover is not None:
        expected_name = voiceover.expanduser().stem + ".mp4"
        if path.name != expected_name:
            errors.append(f"Filename must exactly match voiceover basename: expected {expected_name!r}, got {path.name!r}")

    ffprobe = shutil.which("ffprobe")
    ffmpeg = shutil.which("ffmpeg")
    if not ffprobe:
        errors.append("ffprobe was not found on PATH; install FFmpeg or add its bin folder to PATH")
        return result

    command = [ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]
    probe = subprocess.run(command, capture_output=True, text=True, check=False)
    if probe.returncode != 0:
        errors.append("ffprobe failed: " + (probe.stderr.strip() or f"exit code {probe.returncode}"))
        return result
    try:
        metadata = json.loads(probe.stdout)
    except json.JSONDecodeError as exc:
        errors.append(f"ffprobe returned invalid JSON: {exc}")
        return result

    streams = metadata.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not video:
        errors.append("No video stream found")
    else:
        result["video"] = {
            "codec": video.get("codec_name"),
            "width": video.get("width"),
            "height": video.get("height"),
            "frame_rate": video.get("avg_frame_rate"),
            "duration_seconds": video.get("duration") or metadata.get("format", {}).get("duration"),
            "pixel_format": video.get("pix_fmt"),
        }
        if video.get("codec_name") != video_codec:
            errors.append(f"Video codec mismatch: expected {video_codec}, got {video.get('codec_name')}")
        if video.get("width") != width or video.get("height") != height:
            errors.append(f"Resolution mismatch: expected {width}x{height}, got {video.get('width')}x{video.get('height')}")
        actual_fps = parse_rate(video.get("avg_frame_rate", ""))
        if actual_fps is None or abs(actual_fps - fps) > 0.01:
            errors.append(f"Frame-rate mismatch: expected {fps:g} fps, got {video.get('avg_frame_rate')}")
        if expected_duration is not None:
            raw_duration = video.get("duration") or metadata.get("format", {}).get("duration")
            try:
                actual_duration = float(raw_duration)
                result["video"]["duration_seconds"] = actual_duration
                if abs(actual_duration - expected_duration) > duration_tolerance:
                    errors.append(f"Duration mismatch: expected {expected_duration:.3f}s ± {duration_tolerance:.3f}s, got {actual_duration:.3f}s")
            except (TypeError, ValueError):
                errors.append("Could not verify duration against the expected duration")

    if audio:
        result["audio"] = {"codec": audio.get("codec_name"), "channels": audio.get("channels"),
                           "sample_rate": audio.get("sample_rate"), "duration_seconds": audio.get("duration")}
        if audio.get("codec_name") != audio_codec:
            errors.append(f"Audio codec mismatch: expected {audio_codec}, got {audio.get('codec_name')}")
    elif require_audio:
        errors.append("Audio stream is required but missing")
    else:
        warnings.append("No audio stream found. Confirm that silence is intentional for this story.")

    result["format"] = metadata.get("format", {})
    if not metadata_only:
        if not ffmpeg:
            errors.append("ffmpeg was not found on PATH; use --metadata-only only if a full decode is intentionally unavailable")
        else:
            decode = subprocess.run(
                [ffmpeg, "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"],
                capture_output=True, text=True, check=False
            )
            result["full_decode"] = {"passed": decode.returncode == 0, "return_code": decode.returncode}
            if decode.returncode != 0:
                detail = decode.stderr.strip()
                errors.append("Full-file decode failed: " + (detail[-2000:] if detail else f"exit code {decode.returncode}"))
    else:
        result["full_decode"] = {"passed": None, "skipped": True}
        warnings.append("Full-file decode was explicitly skipped (metadata-only mode).")

    result["sha256"] = sha256_file(path)
    result["ok"] = not errors
    result["note"] = "Technical verification does not replace visual review, full-length listening, or human playback inspection."
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--fps", type=float, default=30.0)
    parser.add_argument("--expected-duration", type=float, help="Expected runtime in seconds from the approved production plan")
    parser.add_argument("--duration-tolerance", type=float, default=0.25, help="Allowed duration difference in seconds (default: 0.25)")
    parser.add_argument("--video-codec", default="h264")
    parser.add_argument("--audio-codec", default="aac")
    parser.add_argument("--require-audio", action="store_true")
    parser.add_argument("--voiceover", type=Path, help="Require output basename to match this source filename exactly")
    parser.add_argument("--metadata-only", action="store_true", help="Skip full-file ffmpeg decode; not recommended for delivery")
    parser.add_argument("--report", type=Path, help="Optional JSON report path; existing files are not overwritten")
    args = parser.parse_args()
    if args.width < 1 or args.height < 1 or args.fps <= 0 or args.duration_tolerance < 0:
        parser.error("width, height and fps must be positive; duration tolerance cannot be negative")
    if args.expected_duration is not None and args.expected_duration <= 0:
        parser.error("expected duration must be positive")
    result = verify_media(args.video, args.width, args.height, args.fps,
                          args.video_codec, args.audio_codec, args.require_audio,
                          args.voiceover, args.metadata_only, args.expected_duration, args.duration_tolerance)
    rendered = json.dumps(result, indent=2)
    if args.report:
        if args.report.exists():
            print(f"ERROR: report already exists: {args.report}", file=sys.stderr)
            return 2
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
