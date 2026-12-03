# Quality Control and Troubleshooting

## Gate 1: Story

- Is the desire clear immediately?
- Is the conflict specific?
- Does each beat change the situation?
- Is the emotional logic believable?
- Is the payoff earned and understandable?
- Is there any filler, repeated information, or generic moralizing?
- Does the first moment create curiosity or emotion?

If story logic is weak, fix it before spending time rendering.

## Gate 2: Visual design

- Does the video match the premium stylized 3D target?
- Are characters original and distinctive?
- Are silhouettes readable?
- Are important faces, hands, and props large enough for a phone?
- Are materials coherent?
- Is lighting motivated and flattering to the action?
- Is the environment finished at the camera framing?
- Is any text spelled correctly and legible?

## Gate 3: Character and scene continuity

- Same face, hair, body proportions, and clothing?
- Props remain consistent and in the correct hands?
- Screen direction and eyelines remain coherent?
- No unexplained changes in damage, dirt, wetness, or wardrobe?
- Lighting and environment continuity maintained?
- The signature shirt text is exact if present?

## Gate 4: Animation and camera

- Does motion have weight and intention?
- Feet grounded?
- Hands contact props correctly?
- No sliding, floating, snapping, clipping, or intersections?
- Expressions evolve with the scene?
- Camera movement motivated?
- Cuts preserve geography?
- No distracting idle motion?

## Gate 5: Sound

- Music supports the emotional arc?
- Ambience matches the location?
- Important actions have appropriate Foley/effects?
- No effect overload?
- Dialogue intelligible if present?
- No clipping, harsh peaks, accidental silence, or abrupt endings?
- Sound syncs with action?
- Mix translates to phone speakers?

## Gate 6: Technical export

- Correct filename?
- 1080 × 1920?
- 30 fps?
- MP4?
- H.264/AAC if specified and available?
- Expected duration?
- Audio stream present when required?
- No missing or corrupted frames?
- File plays from start to finish?
- Numbered render frames pass `scripts/verify_frames.py` where applicable?
- Final MP4 passes `scripts/verify_media.py` with a full decode and the expected technical target?
- SHA-256 and verification report are preserved for the delivered file?

## Review method

1. Review a storyboard or animatic before full production.
2. Inspect still frames from every shot.
3. Review the full video at normal speed.
4. Review a phone-sized preview.
5. Listen to the complete soundtrack separately and with picture.
6. Inspect technically with metadata/decode tools and run the repository verification helpers when available.
7. Fix issues and repeat the relevant checks.

Do not rely only on a single representative frame. Continuity errors often occur between shots.

## Severity

- **Blocker:** story cannot be understood, missing shot, broken render, corrupted file, wrong aspect ratio, missing required audio, major character identity failure.
- **Major:** poor acting, visible clipping, continuity error, illegible essential text, bad sound sync, serious exposure or lighting issue.
- **Minor:** small artifact not visible at phone size, slight timing imperfection, nonessential polish opportunity.

Fix all blockers and majors before delivery. Minor issues may be reported if time or tool limitations prevent correction.

## Troubleshooting principles

- Reproduce the failure with the smallest test.
- Read the actual error message and identify the failing layer.
- Check version/API compatibility before rewriting everything.
- Preserve working files and make a backup before risky changes.
- Change one cause at a time.
- Do not repeatedly rerun an unchanged failing command.
- Prefer simpler reliable methods over complex fragile systems.
- Report what failed and what remains blocked.

For helper commands, optional dependencies, and safe recovery, follow `references/automation-and-recovery.md`. A missing FFmpeg/Pillow installation must be reported; do not pretend the corresponding check ran.

## Honest completion states

**Completed:** final MP4 exists, metadata and playback verified, quality checks performed.

**Partially completed:** some assets, scenes, scripts, or previews exist, but final MP4 or full QC is incomplete. Name the exact completed and missing items.

**Blocked:** required local tool or asset access is unavailable, and no acceptable fallback can produce the requested result. Provide the most useful runnable artifact and one clear next action.

Never describe a prompt, script, storyboard, or render command as a completed video.
