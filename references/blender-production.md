# Blender Production Standard

## Blender is primary

Blender is the default 3D engine for Unseen Hunger. Use Blender for modeling or assembling characters, environments, props, materials, lighting, cameras, rigging, animation, and rendering. Three.js is a fallback, not a parallel default.

Do not assume Blender is installed, accessible, or compatible. Inspect the actual execution environment first. Record the Blender version and available render engines. Do not invent successful local execution.

## Preflight

Check, as available:
- Blender executable and version;
- operating system and permissions;
- CPU/GPU and supported render device;
- available memory and disk space;
- installed add-ons and asset libraries;
- Python version bundled with Blender;
- FFmpeg availability and version;
- output directory permissions and free space.

Do not make the user install large dependencies until you know they are required. Do not assume administrator privileges.

## Scene organization

Use clear collections such as:
- CHARACTERS
- ENVIRONMENT
- PROPS
- LIGHTS
- CAMERAS
- FX
- REFERENCES

Use stable object names and meaningful material names. Keep reusable character assets separate from shot-specific scene elements when practical. Apply transforms when appropriate. Set units, frame rate, frame range, color management, and render resolution explicitly in the scene.

## Version-aware scripting

Blender's Python API changes across releases. Inspect the installed version and validate API calls against it. Avoid assuming a script written for Blender 5.x works on Blender 4.x or vice versa. Prefer documented APIs and small test scripts before generating a full scene.

Scripts must:
- be deterministic where possible;
- use explicit object and collection names;
- avoid destructive operations outside the target project;
- save a project copy before risky modifications;
- fail loudly with useful error messages;
- avoid hidden network calls;
- not delete user files or overwrite source assets;
- log key operations and output paths.

## Modeling and asset strategy

Use the best available legal asset source:
1. existing user-owned project assets;
2. original procedural or manual modeling;
3. permissively licensed assets with attribution where required;
4. public-domain assets with provenance checked.

Do not use ripped game assets, stolen models, or unclear-license downloads. Inspect geometry, topology, UVs, textures, rig compatibility, scale, and material setup before adopting an asset.

Build only the geometry needed for the camera, but ensure all visible surfaces are finished. Avoid obvious intersections, floating objects, bad topology artifacts, and inconsistent scale.

## Materials and shading

Use physically coherent materials and deliberate roughness/specular response. Skin, fabric, hair, metal, wood, stone, glass, and liquids should read differently. Avoid waxy skin, overly glossy fabric, noisy procedural textures, and excessive bump/displacement.

Choose a color-management transform and exposure intentionally. Maintain the same settings across shots unless a motivated change is required. Check highlight clipping, shadow crush, skin tone, and color shifts.

## Rigging and animation

Use a production rig appropriate to the character and required acting. Validate:
- deformation at shoulders, elbows, wrists, hips, knees, ankles, neck, and face;
- foot contact and ground penetration;
- hand contact with props;
- eye direction and blink timing;
- facial expressions;
- cloth/hair simulation stability if used.

Prefer reliable animation over complicated simulation. Use keyframes and constraints where predictable. Bake simulations when needed for stable rendering. Do not add physics simulations merely because they are available.

## Rendering strategy

Render representative frames and low-cost previews before the final output. Use an image sequence for long or complex renders where practical so interrupted jobs can resume without losing all progress. Choose Eevee or Cycles based on visual needs and measured performance, not habit. Use denoising and sampling appropriate to the scene. Verify transparency, color management, motion blur, shadows, and frame range.

For image-sequence workflows, assemble and encode with a verified FFmpeg command. Confirm frame numbering, frame count, frame rate, color space, and no missing frames.

## Blender-to-edit handoff

Deliver:
- .blend project when available and requested;
- generated assets and textures with clear relative paths;
- rendered image sequence or shot files;
- a short manifest of shot names, frame ranges, frame rate, resolution, and dependencies;
- logs or errors that affect reproducibility.

Do not describe a .blend file as complete unless it was actually saved and checked. Do not claim a render succeeded until output files are inspected.
