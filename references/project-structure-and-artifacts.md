# Project Structure and Canonical Artifacts

## Recommended project layout

Use a separate folder per video:

```text
unseen-hunger-project/
  brief/
    story-brief.md
    beat-sheet.md
    production-plan.md
  preproduction/
    storyboard/
    animatic/
    shot-list.csv
    continuity-sheet.md
  assets/
    characters/
    environments/
    props/
    textures/
    audio/
    references/
    asset-manifest.csv
  blender/
    project.blend
    scripts/
    caches/
  renders/
    previews/
    frames/
    shots/
  edit/
    remotion/
    timeline-notes.md
    sound-spotting.csv
  output/
    final-name.mp4
  reports/
    render-report.md
    qc-report.md
```

Adapt only when the actual tools require a different structure. Do not create empty folders or unnecessary project scaffolding.

## Canonical artifacts

Each production should maintain these lightweight records:
- Story brief: premise, want, stakes, conflict, payoff, target runtime.
- Beat sheet: ordered beats and intended audience response.
- Production plan: tools, versions, format, dependencies, costs, and fallback.
- Shot list: shot IDs, duration, camera, action, sound, continuity.
- Character sheets: stable descriptions and visual reference.
- Continuity sheet: visual facts that must remain consistent.
- Asset manifest: filename, source, license, version, path, shot usage.
- Sound spotting sheet: cue, time, purpose, source, layer, gain/transition notes.
- Render report: settings, command/tool, output, errors, duration, metadata.
- QC report: findings, severity, exact location, fix, verification.

For a very short/simple video, combine records into one document rather than creating bureaucracy. The purpose is to prevent omissions and preserve decisions, not generate paperwork.

## Naming

Use stable shot IDs such as SH010, SH020, SH030. Use descriptive asset names and consistent character IDs. Avoid renaming source files unexpectedly.

When a supplied voiceover filename exists, final MP4 name must match it exactly except for extension. Preserve spaces, punctuation, and capitalization.

## Reproducibility

Record tool versions and critical render settings. Keep source scripts and scene files. Do not commit huge rendered media or private user references to the public GitHub repository. Store project-specific assets locally unless the user explicitly requests otherwise.

## Privacy

This repository is public. Never upload the user's reference photo, private video, personal information, credentials, tokens, or local file paths without explicit approval. The Skill's source code and generic templates belong in GitHub; private production assets belong in the user's project folder.
