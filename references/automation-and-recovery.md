# Production Automation, Verification, and Recovery

These helpers turn selected production rules into repeatable checks. They are deliberately small, dependency-light, and non-destructive. They do not replace the director's visual judgment or Blender/Remotion.

## Runtime requirements

- Python 3.9 or newer for the standard-library tools.
- FFmpeg (ffmpeg and ffprobe on PATH) for full MP4 verification.
- Pillow is optional and used only by contact-sheet generation.

Do not install packages globally just to run one check. Prefer an existing project virtual environment. Never install a dependency, add-on, model, or executable from an unreviewed source.

## Commands

Run from the repository root or use absolute script paths.

### Validate one video's project structure

~~~powershell
python scripts/validate_project.py "D:\UnseenHunger\projects\story-name"
python scripts/validate_project.py "D:\UnseenHunger\projects\story-name" --json
~~~

This checks the canonical project folders, recommended records, and zero-byte MP4 files. Missing recommended items are warnings by default. Use --strict only when the project is expected to be fully archived. It does not create missing folders or claim that a scene/video is valid.

### Verify rendered image sequences

~~~powershell
python scripts/verify_frames.py "D:\UnseenHunger\projects\story-name\renders\shots\SH010"
python scripts/verify_frames.py "D:\UnseenHunger\projects\story-name\renders\shots\SH010" --json
~~~

Checks PNG signatures/chunk CRCs/required chunks, JPEG dimensions and end marker, zero-byte files, numbered-frame gaps, duplicate frame numbers, and consistent dimensions. It does not detect visual defects, bad animation, or every possible decoder-level issue.

Use one folder per shot or one clearly named sequence. Do not mix unrelated shots in a folder: dimension and numbering checks are sequence-oriented.

### Create a contact sheet

~~~powershell
python -m pip install Pillow
python scripts/create_contact_sheet.py "D:\UnseenHunger\projects\story-name\renders\shots\SH010" "D:\UnseenHunger\projects\story-name\reports\SH010-contact-sheet.jpg"
~~~

Pillow is optional. The script samples at most 120 frames by default to keep sheets manageable. Set --limit 0 to include every frame. It refuses to overwrite an existing output unless --overwrite is explicitly supplied. Inspect the sheet at phone size and inspect important frames individually at full resolution.

### Verify final MP4

~~~powershell
python scripts/verify_media.py "D:\UnseenHunger\projects\story-name\output\story-name.mp4" --require-audio --report "D:\UnseenHunger\projects\story-name\reports\media-verification.json"
~~~

Default delivery target is 1080×1920, 30 fps, H.264 video, and AAC audio. The tool checks streams and metadata, runs a full-file FFmpeg decode, and records a SHA-256 digest. Use --voiceover "path\source voiceover.wav" when the final MP4 must exactly match the voiceover basename. Use --metadata-only only as an explicitly documented exception; it skips full-file decoding and is not a full delivery pass.

A no-audio warning is not automatically an error unless --require-audio is set. Decide whether silent output is intentional for the specific story.

## Safe render and recovery protocol

1. Save the approved Blender project and preserve the previous known-good file before risky changes.
2. Render each shot to its own numbered image-sequence directory. Keep previews, final frames, and final MP4 in separate folders.
3. Before a long render, render a short frame range and inspect a contact sheet. Confirm camera, vertical framing, lighting, materials, and character continuity.
4. After an interrupted render, do not assume the last frame written is complete. Run verify_frames.py; quarantine or move suspect files manually only after confirming what they are. The verifier never deletes or repairs frames.
5. Resume only missing frame ranges after checking that all retained frames belong to the same approved scene, settings, and render version. Do not mix frames from changed lighting, camera, character, or render settings.
6. If the scene or settings changed, render the affected shot into a new clean sequence folder. Do not silently overwrite the approved sequence.
7. Inspect contact sheets and representative full-resolution frames before editorial assembly.
8. After Remotion export, run verify_media.py, then watch the complete MP4 and listen to the complete soundtrack. Automated checks cannot judge acting, story clarity, visual artifacts, emotional pacing, or mix quality.

## Failure handling

- Reproduce a failure with the smallest useful frame range or media file.
- Preserve logs and the last known-good project.
- Fix the underlying cause before retrying. Do not repeatedly rerun an unchanged failing command.
- Allow at most one retry for a clearly transient software failure after checking the logs. Stop on hardware, memory, disk, overheating, or repeated corruption symptoms; do not launch automatic retry loops.
- Never kill arbitrary processes, delete caches or source assets, or overwrite approved work as an automatic recovery action.
- Record the failing shot/frame range, error, corrective action, and verification result in the render report.

## Automated tests

~~~powershell
python -m unittest discover -s tests -v
~~~

The tests use only the Python standard library. Run them after changing the helper scripts. The contact-sheet script has an optional Pillow dependency and is tested manually in an environment where Pillow is installed.
