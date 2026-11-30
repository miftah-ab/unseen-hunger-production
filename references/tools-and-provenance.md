# Tools, Licensing, and Provenance

## Tool decision tree

1. Can the current environment access the user's local Blender installation through a verified connector or execution tool?
   - Yes: inspect version and run a small safe test.
   - No: do not claim local control. Generate a complete Blender Python script or project handoff.
2. Is Blender a reasonable fit for the shot?
   - Yes: use Blender.
   - No, with a concrete technical reason: use Three.js as a fallback and document the reason.
3. Is the project ready for editorial assembly?
   - Use Remotion by default.
   - Consider HyperFrames only for a specific proven benefit.
4. Is an external dependency necessary?
   - Check whether an installed tool already solves the task.
   - Inspect license, maintenance, compatibility, security, and installation cost.
   - Ask before any paid dependency or service.

## Environment distinction

Claude.ai web, Claude Desktop, browser-based code execution, a remote container, and the user's Windows desktop are different environments. Never infer that one can access another.

A generated Python script is not an executed Blender scene. A file in a hosted sandbox is not automatically on the user's computer. A command shown in text is not proof that it ran. Verify the actual tool response and output files.

## Zero-cost rule

Use free, locally executable tools by default. Do not start trials, subscriptions, paid API usage, paid credits, or purchases without explicit approval. Avoid workflows that quietly require a paid account after initial setup.

Do not recommend Pexels or Pixabay. Do not assume "free" means commercial-use permission.

## Open-source skill adaptation

The user wants techniques learned from strong existing open-source skills and customized into an original production system. Follow this process:
1. Find the original repository and exact source file.
2. Inspect the license and whether it covers the intended reuse.
3. Read relevant instructions, scripts, dependencies, and install hooks.
4. Check for credential access, network calls, telemetry, destructive file operations, shell commands, or obfuscated code.
5. Extract general techniques and workflow ideas.
6. Write original Unseen Hunger-specific instructions. Do not copy substantial prose or entire skills.
7. Preserve attribution and include license notices when required.
8. Record source URL, license, date reviewed, and what was adapted.

If a license is absent, unclear, or incompatible, do not copy its text or code. You may independently apply general ideas without reproducing protected expression.

## Initial inspiration sources reviewed

These repositories were identified as useful technique references. Re-check their current contents and license before any future reuse; repository status and licenses can change.

- EL4CTEO/blender-skills: https://github.com/EL4CTEO/blender-skills
  - Areas to study: Blender animation workflows, facial shape keys, rendering practices.
  - Do not import every technique. Stylized NPR/toon techniques are not the default look for this channel.
- haidrrrry/claude-remotion-skill: https://github.com/haidrrrry/claude-remotion-skill
  - Areas to study: Remotion motion design, timing, preview/render verification, design rules.
- jdjf39/video-creator-skills: https://github.com/jdjf39/video-creator-skills
  - Areas to study: cinematic picture/sound timeline, render-measure-critique loop, editorial workflow.
  - Audit its dependency stack before adopting anything. Do not assume every dependency is installed or necessary.

These are inspiration and audit targets, not dependencies and not proof that their current code is safe or licensed for copying. The Unseen Hunger Skill is an original, channel-specific workflow.

## Asset manifest

For every external model, texture, font, sound, or other asset, record:
- asset filename and type;
- source URL or provider;
- author/creator;
- license and version;
- commercial YouTube use allowed?;
- attribution required?;
- modifications made;
- date checked.

If any required permission is unclear, do not include the asset in a monetized video.

## Security

- Never paste secrets into prompts or public repositories.
- Do not commit API keys, access tokens, cookies, private user files, or machine-specific secrets.
- Review downloaded scripts before execution.
- Avoid elevated/admin permissions unless strictly necessary.
- Never execute a third-party installation script blindly.
- Do not let a production script recursively delete directories or overwrite source assets.


## Additional research reviewed (30 November 2026)

The following sources informed the production architecture. They were reviewed as references for ideas and workflows, not copied wholesale. Re-check versions, licenses, and documentation before adopting code or dependencies.

- Blender Manual, Animation & Rigging: https://docs.blender.org/manual/en/latest/animation/
  - Adapted concepts: armatures, constraints, actions, F-curves, shape keys, drivers, motion paths, and version-aware API discipline.
- Blender Studio Pipeline Overview: https://studio.blender.org/tools/pipeline-overview/introduction
  - Adapted concepts: editorial/previs, concept, asset creation, rigging, shot assembly, animation, lighting, rendering, and task review as connected departments.
- Blender Studio Design Principles: https://studio.blender.org/tools/pipeline-overview/design-principles
  - Adapted concepts: editorial-centric decision making, Blender-first pipeline, add-ons only when justified, and review/approval.
- Remotion Agent Skills: https://www.remotion.dev/docs/agents/skills
  - Official skill index. Use it as the authoritative starting point for current Remotion-specific instructions. Do not vendor third-party skills without checking their licenses.
- Remotion Composition and Render docs: https://www.remotion.dev/docs/composition and https://www.remotion.dev/docs/render
  - Adapted concepts: explicit composition dimensions/fps/frame count, deterministic sequencing, and render verification.
- haidrrrry/claude-remotion-skill: https://github.com/haidrrrry/claude-remotion-skill
  - MIT license was identified in the repository search result. Studied reusable motion-design and render-inspection ideas. Do not copy its full skill text or enforce stylistic rules that conflict with Unseen Hunger's cinematic 3D story format.
- EL4CTEO/blender-skills: https://github.com/EL4CTEO/blender-skills
  - The inspected Blender animation and rendering skills declare MIT. Studied blocking/breakdown/spline/polish, retargeting, frame-sequence rendering, and preview/final render practices. Any copied code must retain the upstream license notice and be tested against the installed Blender version.
- OpenMontage: https://github.com/OpenMontageInc/OpenMontage
  - Repository identifies its license as GNU AGPLv3. Studied architecture ideas only: stage artifacts, pipeline manifests, review gates, checkpoints, capability discovery, provenance, and post-render QA. No OpenMontage code or substantial Skill text is copied into this repository. This project does not adopt its large tool stack or paid-provider assumptions.
- Blender MCP community project: https://github.com/teamipc/blender-mcp
  - Studied the local add-on + MCP bridge pattern. Arbitrary Python execution in Blender is powerful and risky; use only a reviewed, trusted local integration, save backups, and never assume Claude.ai web has local desktop access.
- Animation principles reference: https://helpcentre.toonboom.com/hc/en-ca/articles/57087608774931-About-the-12-Principles-of-Animation
  - Adapted the established principles as practical performance guidance, not as a rigid cartoon style checklist.

## Research limitations

A web search result or repository README is not a complete security audit. Before installing any third-party tool, inspect its actual source, dependency lockfiles, install scripts, license, permissions, network behavior, and compatibility. The current Skill deliberately does not vendor Blender MCP, OpenMontage, or any other external runtime.
