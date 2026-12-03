# Production Pipeline and Stage Gates

This document defines the repeatable production path. It is intentionally lightweight enough for one creator and one workstation. Do not build a studio-sized bureaucracy.

## Pipeline overview

Idea/input → story lock → visual development → storyboard/animatic → asset build → animation → shot review → final lighting/render → edit/sound → final export → QC → delivery.

Each stage must leave a usable artifact. The next stage consumes that artifact rather than relying on vague chat history.

## Stage 0: Intake and capability audit

Record:
- input type: idea, script, voiceover, reference image, reference video, or existing project;
- target platform and requested runtime;
- output format and exact filename rule;
- available reference assets;
- available tools and versions;
- whether local Blender execution is actually connected;
- budget: default zero;
- known blockers.

Inspect source media with metadata tools rather than guessing from filenames. Never claim a tool exists until verified.

## Stage 1: Story lock

Produce a story brief and beat sheet. Check hook, protagonist desire, stakes, obstacle, escalation, choice, payoff, and visual clarity. If a supplied script is locked by the user, do not rewrite it silently. Offer only necessary production clarifications.

**Gate:** the story can be summarized in one sentence and its ending is understandable.

## Stage 2: Visual development

Produce:
- character sheets and stable IDs;
- environment and prop descriptions;
- material and lighting direction;
- visual motif;
- shot list with action, camera, duration, and continuity;
- asset manifest.

Creative direction is chosen for this story. Do not reuse a previous video's palette, set, cast, or shot pattern by default.

**Gate:** every shot has a clear purpose and required assets are identified.

## Stage 3: Storyboard and animatic

Create storyboard frames or simple blocking previews for every shot. Assemble a rough animatic with temporary timing and temporary sound where possible. Use simple geometry or proxy characters if final models are not ready.

Check:
- story reads without narration;
- screen direction and geography are clear;
- action is visible in vertical framing;
- runtime and shot rhythm work;
- payoff lands.

**Gate:** do not spend time on final character polish or expensive final rendering until the animatic works.

## Stage 4: Asset build

Create or prepare reusable characters, rigs, sets, props, materials, and audio. Record asset provenance and continuity details. Validate imported assets and licenses. Save a working .blend file before major operations.

**Gate:** assets meet the approved design and can be opened/reused.

## Stage 5: Animation

Animate in passes:
1. blocking and key poses;
2. breakdowns and arcs;
3. spline and spacing;
4. body mechanics and contact;
5. face, eyes, hands, secondary motion;
6. polish and continuity.

Render playblasts before final-quality renders. Use animation review notes with shot/time/frame references.

**Gate:** the action reads, has weight, and does not contain obvious contact or continuity errors.

## Stage 6: Lighting and shot rendering

Lock camera, framing, color management, lighting, and render settings. Render representative frames and a short range first. For long renders, prefer numbered image sequences so interrupted jobs can resume. Keep shots as separate outputs when this improves revision and reuse.

**Gate:** inspect all shots at final aspect ratio and representative frames at full resolution before full render. For numbered PNG/JPEG output, run `python scripts/verify_frames.py <shot-frames-folder>` to catch incomplete/corrupt files, numbering gaps, and dimension drift. Generate a contact sheet for visual review when Pillow is available. Do not assemble an unchecked sequence.

## Stage 7: Editorial and sound

Assemble the story in Remotion by default. Use the animatic as timing reference. Add transitions only when motivated. Build the soundtrack from the spotting sheet: music, ambience, Foley, designed effects, silence, and optional dialogue. Check sync and mix translation.

**Gate:** the edit works at normal speed and sound supports rather than obscures the story.

## Stage 8: Export and QC

Render exact target dimensions, frame rate, codec, filename. Verify the encoded file using metadata and decode/playback. Inspect several time points and listen to the entire video.

**Gate:** no blockers or major defects remain. Run `python scripts/verify_media.py <final.mp4>` with FFmpeg available; require the expected 1080×1920, 30 fps, H.264/AAC target unless the approved delivery plan explicitly differs. Use `--require-audio` when the story requires a soundtrack. The script performs a full decode and records SHA-256. Automated verification does not replace watching the complete video and listening to the complete soundtrack.

## Stage 9: Delivery and archive

Deliver final MP4, source project/scripts where useful, asset manifest, and a concise render report. Keep generated intermediates separate from final exports. Preserve project state so revisions can resume.

## Automation and recovery

Use `references/automation-and-recovery.md` for exact commands, dependencies, test instructions, and safe recovery rules. Helpers are non-destructive: they report problems but do not delete, repair, or overwrite source frames. Resume only verified missing ranges from the same approved scene and render settings. If settings change, render to a new sequence directory.

## Review protocol

A review finding must contain:
- severity: blocker, major, minor, or investigation;
- exact shot, frame, timecode, or file location;
- observed problem;
- why it matters;
- concrete corrective action.

Do not invent findings. If an artifact cannot be inspected, say so.

Run no more than two focused correction passes per stage unless the user requests deeper polish. Prioritize blockers and major issues. Do not spend hours on a minor detail while story clarity or rendering is broken.

## Approval stops

Ask the user before:
- changing a locked story/script meaning;
- changing the character reference or signature design;
- switching away from Blender as primary when it changes the visual outcome;
- using a paid tool, API, credit, asset, or service;
- materially changing runtime, platform, or final delivery promise;
- using external copyrighted material with unclear rights.

Do not ask approval for routine reversible creative decisions inside the approved brief.
