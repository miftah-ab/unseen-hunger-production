# Unseen Hunger Production Skill

A channel-specific Claude Skill for producing original, premium, story-driven Unseen Hunger YouTube videos.

## Core pipeline

- Blender: primary 3D production engine.
- Three.js: fallback only when Blender is not reasonably executable or suitable.
- Remotion: preferred final edit, audio synchronization, and MP4 delivery.
- HyperFrames: optional, only when it offers a concrete advantage.

## Install in Claude

1. Download this repository as a ZIP, or package the `SKILL.md` and its `references/` folder into a Skill ZIP.
2. The ZIP must contain the Skill folder at its root, with `SKILL.md` directly inside that folder.
3. Upload/enable the Skill in Claude's Skills settings.
4. Keep the reference files alongside `SKILL.md`. Do not upload only the main file.

## Important execution limitation

Claude.ai does not automatically control Blender installed on a local Windows machine. Direct Blender operation requires a verified local connector or execution route. Otherwise Claude should create runnable Blender scripts and clearly state that the user must execute them locally.

## Repository structure

- `references/production-pipeline.md`: stage-by-stage workflow and approval gates.
- `references/storyboard-and-previz.md`: storyboard, animatic, and reference-video analysis.
- `references/character-animation.md`: blocking-to-polish character performance method.
- `references/rendering-and-performance.md`: preview ladder, render reliability, and optimization.
- `references/project-structure-and-artifacts.md`: project folders and canonical records.
- `templates/`: reusable shot list, sound spotting, asset manifest, continuity sheet, and render report.

- `SKILL.md`: entry point and non-negotiable production rules.
- `references/`: detailed channel, story, visual, Blender, cinematography, sound, editing, quality, and licensing standards.

## Principles

- Story first, polished visual storytelling.
- Original characters based on the user's supplied style reference, not copied characters.
- The Unseen Hunger shirt appears only when it naturally belongs in the story.
- No paid tools or assets without approval.
- No false claims about execution or final renders.
- No thumbnail guidance in this video-production Skill.
