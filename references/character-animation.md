# Character Animation: Practical Production Method

## Goal

The target is expressive, appealing stylized 3D acting with believable weight. A technically moving rig is not automatically good animation. The audience must read intention, thought, and consequence.

## Start with the performance

For each acting shot, define:
- what the character wants in this exact moment;
- what they think is happening;
- what changes their mind or emotion;
- where their attention is directed;
- the dominant emotion and any concealed emotion;
- the physical action that reveals the thought.

Avoid generic idle animation. Every gesture, eye movement, pause, and posture change should be motivated.

## Animation passes

### Pass 1: Blocking

Use a small number of strong key poses. Prioritize silhouette, balance, screen direction, timing, and clear intent. Use stepped/constant interpolation while judging the poses. For a walk, establish contact, down, passing, and up poses before refining.

### Pass 2: Breakdowns

Define the path and mechanics between key poses. Check arcs, weight shifts, anticipation, recoil, and the timing of hands, head, torso, and feet. Avoid simply letting software interpolate between weak poses.

### Pass 3: Spline and spacing

Refine interpolation and spacing. Use the Graph Editor or appropriate animation tools to control acceleration, deceleration, holds, and overshoot. Watch for unwanted pops, foot sliding, and floaty movement.

### Pass 4: Body mechanics and contact

Check:
- center of gravity and balance;
- planted feet and weight transfer;
- hand contact with props and other characters;
- believable reach, grip, push, pull, lift, and impact;
- ground contact and collisions;
- body follow-through and recovery.

For contact-heavy actions, prioritize clear contact and weight over elaborate secondary motion.

### Pass 5: Face and eyes

Use facial controls/shape keys appropriate to the rig. Animate brows, eyelids, gaze, jaw, mouth, and head together. Eyes should lead or react with intention. Avoid constant blinking or random eye darts. Hold a meaningful expression long enough to read.

For dialogue, use phoneme/viseme timing that matches actual audio. For silent storytelling, do not animate lip movement without a reason.

### Pass 6: Secondary motion and polish

Add subtle overlap in hair, clothing, accessories, hands, and torso where it supports the action. Use physics/simulation only when stable and worthwhile. Bake simulations for reliable renders when needed. Do not add noise or constant motion to make the character appear alive.

## Foundational animation principles

Apply the principles as tools, not as a checklist that makes every movement cartoony:
- staging and appeal;
- anticipation;
- timing and spacing;
- arcs;
- follow-through and overlapping action;
- secondary action;
- pose-to-pose planning;
- controlled exaggeration;
- solid form and volume;
- slow-in/slow-out where appropriate.

For this channel's mature stylized look, exaggeration should clarify thought and emotion without turning every performance into slapstick.

## Character rig requirements

Choose a rig based on the actual shot requirements. A short with simple body acting may not need a highly complex facial rig. A close-up emotional story may require more facial controls.

Validate:
- deformation at shoulders, elbows, wrists, hips, knees, neck;
- hand and finger control for important props;
- foot IK or equivalent contact controls;
- eye aim and blink controls;
- brows, eyelids, jaw, and mouth shapes when needed;
- stable rest pose and consistent scale.

Do not assume a particular rig, add-on, naming scheme, or Blender version. Inspect the rig first.

## Mocap and retargeting

Motion capture or Mixamo-style clips can be a starting point, not the finished performance. Confirm license/usage rights. Inspect source and target rest poses, bone mapping, scale, root motion, and frame rate. Retarget to the actual character rig, then clean foot contact, hands, timing, and acting. Do not use raw mocap when it conflicts with the character's emotion or visual style.

## Shot-specific review

Review at least:
- first pose;
- anticipation;
- contact/action peak;
- recovery;
- final pose.

For a close-up, review face and eyes frame-by-frame around emotional changes. For locomotion, review foot plants and pelvis movement. For prop interaction, inspect hands and prop contact.

## Animation references

Use Blender's current manual for the installed version. The Blender animation system includes armatures, constraints, actions, F-curves, drivers, shape keys, and motion paths. API structures can change between versions; do not copy version-specific snippets without checking the target version.

Useful starting point: https://docs.blender.org/manual/en/latest/animation/
