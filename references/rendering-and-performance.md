# Rendering, Performance, and Reliability

## Choose render engine by measured needs

- Eevee: fast look development and many stylized real-time workflows. Validate lighting, shadows, reflections, and effects at target quality.
- Cycles: use when path-traced lighting, indirect light, reflections, transmission, or other scene requirements justify the cost.
- Workbench: playblasts, clay previews, rig/animation review, and technical inspection.

Do not select based on reputation. Render a representative frame with the installed Blender version and compare visual quality and time.

## Render ladder

1. **Viewport/playblast:** fastest check for framing, motion, and timing.
2. **Low-cost preview:** reduced resolution and conservative samples/settings.
3. **Shot test:** a short representative frame range with final lighting and materials.
4. **Final render:** only after approval of the preview.
5. **Encoded final:** assemble frames and audio in the editorial pipeline.

Record settings and timings so a failed render can be reproduced.

## Resolution and frame rate

Project default is 1080 × 1920 at 30 fps. Keep scene frame rate, Remotion composition fps, and source footage interpretation consistent. Do not silently reinterpret frame rates. Verify output metadata.

## Render resilience

For long or complex shots, render numbered image sequences rather than directly to one MP4. If the render stops, resume missing frames rather than restarting the entire job. Use clear frame numbering and verify no gaps or duplicates before assembly.

Use temporary low-resolution settings for previews. Never overwrite final frames with previews. Keep previews and final frames in separate folders.

## Performance choices

Measure before optimizing. Consider:
- render engine;
- samples and adaptive sampling;
- denoising;
- light count and size;
- shadow/reflection features;
- texture resolution and memory;
- subdivision levels;
- volumetrics and transparency;
- geometry complexity;
- motion blur;
- persistent data;
- CPU/GPU device and driver availability.

A high sample count is not automatically better. A noisy scene may benefit more from better lighting, adaptive sampling, denoising, or simpler materials than from brute-force samples.

## Color management

Choose a view transform and exposure deliberately, then keep them consistent across shots. Inspect highlights, skin, blacks, saturation, and contrast on both a desktop display and a phone-sized preview. Do not switch color management between shots without a motivated reason.

## Blender scripting safeguards

- Detect Blender version and render engine availability.
- Avoid hard-coded enum values unless verified.
- Save a backup before major changes.
- Use absolute paths only where required; prefer project-relative paths.
- Make output directories explicit.
- Log frame ranges, settings, elapsed time, and errors.
- Do not delete or overwrite user source assets.
- Run a one-frame test before a full animation render.

## Blender CLI example pattern

Use the installed executable path and verify its version first. A typical background render pattern is:

```powershell
blender -b project.blend -o "//renders/shot_####" -F PNG -s 1 -e 90 -a
```

This is an example pattern, not a guaranteed command for every installation. Confirm paths, flags, engine, and output format against the installed Blender version.

## Image sequence to video

Use FFmpeg only after confirming it is installed. Check frame numbering and expected count. Use explicit frame rate and output codec. Verify the final video with ffprobe or equivalent. Never report a successful export merely because FFmpeg returned without a visible error.

## Useful references

- Blender animation/render manual: https://docs.blender.org/manual/en/latest/
- Blender Studio pipeline overview: https://studio.blender.org/tools/pipeline-overview/introduction
- Blender Studio design principles: https://studio.blender.org/tools/pipeline-overview/design-principles
