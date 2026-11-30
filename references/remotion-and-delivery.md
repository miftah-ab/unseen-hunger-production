# Remotion Editing and Delivery

## Role of Remotion

Remotion is the preferred final assembly layer. Use it to sequence rendered shots, manage timing, create story-relevant transitions, synchronize audio, mix soundtrack layers, add controlled typography when needed, and render the final MP4.

Do not force Remotion to become a replacement for Blender's full 3D workflow. Keep the boundary clear: Blender creates 3D shots/assets; Remotion assembles and delivers the finished video.

## Preflight

Inspect the actual project and installed versions:
- Node.js and npm;
- Remotion packages and CLI version;
- FFmpeg and available encoders;
- Chromium/Chrome Headless Shell availability;
- project dependencies and lockfile;
- source media codecs, dimensions, frame rates, durations, and audio streams;
- output directory and disk space.

Do not update dependencies blindly. Preserve the user's existing package manager and lockfile. Avoid unnecessary installs and paid services.

## Project discipline

- Keep source assets in stable directories.
- Use relative paths where possible.
- Separate source media, generated shots, audio, previews, and final exports.
- Use deterministic composition names and explicit frame counts.
- Avoid embedding huge media files as base64.
- Keep reusable components simple and documented.
- Avoid unnecessary effects that slow rendering or reduce visual quality.

## Timeline and composition

Define the output composition explicitly:
- width 1080;
- height 1920;
- fps 30;
- exact duration in frames;
- background color or image;
- audio tracks and gain;
- sequence start/end frames;
- transitions and overlaps.

Use frame-based timing to avoid drift. Verify that each source shot's frame rate and duration are handled correctly. Avoid unintended black frames, frozen frames, gaps, or overlaps.

## Audio assembly

Use the sound spotting sheet. Keep music, ambience, Foley, effects, and dialogue on clearly managed tracks or layers. Set gains intentionally. Add fades and transitions where required. Do not normalize blindly or clip peaks. Confirm audio/video sync in the final render.

## Rendering

Use the Remotion CLI and commands supported by the installed version. Do not assume command flags from a different version. Prefer a low-resolution or short-range preview first when feasible. Then render the full composition. Capture errors and fix the underlying issue rather than repeatedly rerunning unchanged commands.

## Exact filename rule

When the user supplies a voiceover file and the final video corresponds to it, the final MP4 filename must exactly match the voiceover filename, changing only the extension to .mp4.

Example:
- input: `11-Congress found a way to collect taxes from.wav`
- output: `11-Congress found a way to collect taxes from.mp4`

Do not add "final", "render", version numbers, dates, channel names, or other prefixes/suffixes. Preserve spaces, punctuation, capitalization, and numbering. If no voiceover file is supplied, choose a clear user-approved or story-derived filename and keep it stable.

## Export target

Default:
- MP4 container;
- H.264 video;
- AAC audio;
- 1080 × 1920;
- 30 fps;
- progressive frames;
- portrait 9:16.

Use a compatible encoder actually available in the environment. If a requested codec is unavailable, report the limitation and use the closest practical supported option only when it does not compromise delivery. Do not claim H.264/AAC if the actual file uses something else.

## Verification

After rendering:
- confirm exact path and filename;
- confirm file exists and is non-zero;
- inspect metadata with available tools such as ffprobe;
- confirm resolution, frame rate, duration, codecs, and audio stream;
- decode or play the file;
- inspect beginning, middle, ending, and complex transitions;
- listen to the complete audio;
- confirm no black/frozen/missing frames or unintended silence.

A successful command exit code alone is insufficient. A script file alone is not a render. A preview is not the final export.

## HyperFrames

HyperFrames is optional. Use it only if its actual capabilities and dependencies improve the current production. Do not add it merely because it is available. Do not maintain both HyperFrames and Remotion pipelines for the same job without a clear reason. Keep Remotion as the default assembly workflow unless the user specifically chooses otherwise.

## Final delivery

Deliver the MP4 and, when useful, source project/scripts and a concise manifest. Keep the final output easy to find. State only verified technical specs and quality checks.
