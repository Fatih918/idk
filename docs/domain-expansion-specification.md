# Domain Expansion Simulator — Technical Specification

Status: M0 specification
Project type: local interactive visual experiment
Engine: Panda3D
Primary character presentation: ASCII terminal art
Technique rendering: procedural 3D

## 1. Product goal

Build a keyboard-driven, single-scene visual sequence in which an ASCII-art representation of Satoru Gojo is assembled on screen, then performs the RED, BLUE, and Hollow Purple technique sequence.

The project must run locally without requiring the user to upload images, models, textures, or other assets. Character art, particles, geometry, and visual effects are authored or generated procedurally inside the project.

The visual target is a recognizable fan-made interpretation of the character and techniques. It is not a frame-perfect reproduction of the anime.

## 2. Experience principles

1. No major character, technique, projectile, or effect may appear instantly.
2. Every major visual has an observable formation, stabilization, and completion phase.
3. Keyboard input is state-validated. Invalid steps are rejected and shown in the HUD.
4. The sequence is deterministic enough to test and replay.
5. Visual systems are separated from sequence logic.
6. Reset must safely stop active animations and remove transient scene objects.
7. Performance must be configurable for an integrated-GPU / 8 GB RAM development machine.

## 3. Presentation and scene

- Panda3D owns the application window, render loop, camera, 3D scene, and input.
- The scene uses a dark terminal-inspired environment.
- Gojo is rendered as colored monospace ASCII art in a screen-facing overlay. The character is not a raster image or a 3D character model.
- ASCII art is authored as text frames and displayed through a dedicated renderer. It may use multiple character-density levels for shading and separate color regions for hair, blindfold, skin, and clothing.
- RED, BLUE, and Hollow Purple are procedural 3D effects. They may overlap the ASCII character visually, but must not replace the ASCII character presentation.
- A compact HUD displays the current sequence step, technique name, and valid next key.
- Camera framing remains stable during the initial sequence. Camera shake is reserved for the final projectile impact and must be configurable.

## 4. Keyboard contract

| Key | Action | Valid state |
|---|---|---|
| 1 | Start Gojo assembly | IDLE |
| 2 | Start RED formation | GOJO_READY |
| 3 | Start BLUE formation | RED_READY |
| 4 | Start RED + BLUE fusion | BLUE_READY |
| 5 | Fire Hollow Purple | PURPLE_READY |
| R | Reset the entire sequence | Any state |
| Space | Pause / resume sequence animation | Any active state |
| Escape | Exit application | Any state |

Input rules:
- Keys 1–5 are accepted only in their specified states.
- Invalid input does not skip, queue, or advance a step.
- The HUD briefly explains why an input was rejected.
- Repeated key presses during a transition do not restart or duplicate the active effect.
- Reset cancels all active tasks, clears transient effects, restores the initial camera and HUD, and returns to IDLE.
- Pause freezes sequence time and animation progression. Resume continues from the same progress.

## 5. Sequence state machine

States:

- IDLE
- GOJO_ASSEMBLING
- GOJO_READY
- RED_FORMING
- RED_READY
- BLUE_FORMING
- BLUE_READY
- FUSION
- PURPLE_READY
- FIRING
- IMPACT
- COMPLETED

Allowed transitions:

1. IDLE --1--> GOJO_ASSEMBLING
2. GOJO_ASSEMBLING --completion--> GOJO_READY
3. GOJO_READY --2--> RED_FORMING
4. RED_FORMING --completion--> RED_READY
5. RED_READY --3--> BLUE_FORMING
6. BLUE_FORMING --completion--> BLUE_READY
7. BLUE_READY --4--> FUSION
8. FUSION --completion--> PURPLE_READY
9. PURPLE_READY --5--> FIRING
10. FIRING --projectile reaches impact point--> IMPACT
11. IMPACT --completion--> COMPLETED
12. Any state --R--> IDLE

The state controller owns transition validation. Individual visual effects must not independently change the global sequence state.

## 6. Animation storyboards

### 6.1 Gojo ASCII assembly — key 1

The character begins absent. The final ASCII portrait must be built visibly rather than revealed with a simple fade.

Phases:
1. Scatter: sparse ASCII glyphs appear around the intended character bounds.
2. Silhouette gather: glyphs travel toward approximate head, torso, arms, and legs regions.
3. Head construction: hair outline, head, and blindfold form from top to bottom.
4. Torso construction: neck, shoulders, clothing, arms, and hands assemble.
5. Detail pass: glyphs settle into the final authored ASCII frame; density and color shading are refined.
6. Stabilize: stray glyphs disappear, subtle idle animation begins, and GOJO_READY is entered.

Implementation notes:
- Use authored ASCII frames as the source of truth for the final shape.
- Animate glyph/cell positions toward their target grid cells.
- Use seeded randomness so the assembly can be reproduced in tests and recordings.
- Do not generate a new random character layout every frame.
- Keep a readable final silhouette at the target window size.
- Provide a reduced-effects mode that uses fewer moving glyphs.

### 6.2 RED formation — key 2

Phases:
1. Energy seed: a small red glow begins near Gojo's hand.
2. Particle emission: red particles emerge and spiral around a formation center.
3. Convergence: particles move inward and form a coherent spherical boundary.
4. Core formation: the red orb grows from a small core to its target radius.
5. Stabilize: orbiting particles and a controlled pulse remain active; enter RED_READY.

The RED effect must have a visible center, readable spherical silhouette, and controlled particle count. It must not be represented by a flat red circle alone.

### 6.3 BLUE formation — key 3

Phases:
1. Spatial seed: a blue focal point appears near the opposite hand.
2. Attraction field: nearby particles and procedural debris move toward the focal point.
3. Orb formation: a blue sphere and orbiting field become visible.
4. Distortion: a restrained spatial-warp impression is added using supported shader or geometry techniques.
5. Stabilize: the BLUE orb remains active and enters BLUE_READY.

If a true screen-space distortion shader is too expensive or unreliable, use a cheaper procedural approximation. The effect must degrade gracefully rather than break rendering.

### 6.4 RED + BLUE fusion — key 4

Phases:
1. Alignment: RED and BLUE move from their hand positions toward a shared fusion region.
2. Orbit: the two energies circle the shared center in opposing paths.
3. Spiral convergence: red and blue particle streams interweave and tighten.
4. Contact flash: a brief, controlled flash marks the collision.
5. Color transition: red and blue particle populations transition toward violet.
6. Purple core: a distinct purple energy sphere forms and expands.
7. Stabilize: the purple projectile idles with a visible energy shell; enter PURPLE_READY.

The fusion must visually communicate that RED and BLUE are being combined. Do not simply delete two orbs and spawn a purple orb.

### 6.5 Hollow Purple firing — key 5

Phases:
1. Charge: the purple core brightens and expands slightly.
2. Release: the projectile accelerates forward from the fusion position.
3. Travel: a particle trail and restrained distortion follow the projectile.
4. Impact: the projectile reaches a defined point in the scene and triggers an impact burst.
5. Aftermath: particles disperse, the flash fades, and the sequence enters COMPLETED.

The initial implementation may use a controlled target point rather than an infinite world or destructible environment.

## 7. Animation system contract

Each animation/effect follows a lifecycle:

CREATED -> ASSEMBLING / FORMING -> TRANSFORMING -> STABILIZING -> COMPLETED

Not every effect must use every phase, but each must expose:
- start()
- update(dt)
- is_complete()
- cancel()
- cleanup()

Requirements:
- Use delta time; do not tie motion to frame count.
- Use explicit duration/easing configuration.
- Keep animation time separate from wall-clock time so pause works.
- Use deterministic random seeds where randomness affects repeatable output.
- Cleanup must be idempotent.
- No effect may leave orphaned Panda3D nodes or scheduled tasks after reset.

## 8. Proposed module boundaries

```text
domain-expansion/
├── README.md
├── requirements.txt
├── main.py
├── src/
│   ├── app.py
│   ├── core/
│   │   ├── engine.py
│   │   ├── input_manager.py
│   │   ├── scene_manager.py
│   │   └── task_manager.py
│   ├── sequence/
│   │   ├── controller.py
│   │   ├── states.py
│   │   └── transitions.py
│   ├── character/
│   │   ├── ascii_renderer.py
│   │   ├── gojo.py
│   │   └── frames.py
│   ├── techniques/
│   │   ├── base.py
│   │   ├── red.py
│   │   ├── blue.py
│   │   ├── fusion.py
│   │   └── hollow_purple.py
│   ├── effects/
│   │   ├── particles.py
│   │   ├── energy_sphere.py
│   │   ├── distortion.py
│   │   └── impact.py
│   └── ui/
│       └── hud.py
└── tests/
    ├── test_sequence.py
    ├── test_transitions.py
    └── test_animation_lifecycle.py
```

Dependency direction:
- app composes core, sequence, character, techniques, and UI.
- sequence depends on technique interfaces, not concrete rendering internals.
- character and effects do not own global keyboard input.
- UI reads sequence state and emits user-facing feedback; it does not mutate state directly.
- tests for state transitions should run without opening a Panda3D window wherever practical.

## 9. Performance and reliability constraints

- Particle counts, ASCII assembly density, animation durations, and post-effect quality must be configurable.
- Avoid allocating large numbers of Python objects every frame.
- Reuse particle slots or pooled nodes where practical.
- Keep the first implementation compatible with a modest integrated-GPU system.
- Do not require external image/model downloads.
- A missing optional shader must fall back to a simpler visual effect.
- The application must start with a valid scene and visible HUD even before the sequence begins.

## 10. Milestones and acceptance criteria

### M0 — Specification
- This document is reviewed and treated as the implementation contract.
- Keyboard mapping, sequence order, animation principles, and module boundaries are fixed.

### M1 — Engine bootstrap
- Panda3D opens a non-empty window.
- Camera, dark scene, and HUD are visible.
- Application exits cleanly.
- No technique implementation is required yet.

### M2 — ASCII Gojo
- Key 1 triggers the complete staged assembly.
- Final ASCII portrait remains readable and recognizable.
- Animation uses delta time and can be paused/reset.
- No external image upload is needed.

### M3 — Sequence controller
- All states and transitions are implemented.
- Invalid keys are rejected.
- Reset and pause/resume work from every active state.
- State-machine tests run headlessly.

### M4 — RED
- Key 2 forms a red energy orb through visible particle convergence.
- Completion transitions to RED_READY.

### M5 — BLUE
- Key 3 forms a blue orb and attraction field.
- Completion transitions to BLUE_READY.

### M6 — Hollow Purple
- Key 4 visibly combines RED and BLUE.
- Key 5 fires the resulting projectile and produces an impact.
- No instant replacement of the two source orbs.

### M7 — Polish and optimization
- Timing, particles, lighting, camera feedback, and HUD are tuned.
- Reduced-effects mode works.
- Reset does not leak nodes or tasks.

### M8 — End-to-end acceptance
- Full 1 -> 2 -> 3 -> 4 -> 5 sequence completes.
- Invalid ordering is rejected.
- Pause/resume and reset are verified.
- Application remains usable across repeated runs.

## 11. Out of scope for the first release

- Sukuna / Malevolent Shrine.
- Additional characters or techniques.
- Multiplayer or online features.
- External asset upload workflows.
- Physics-based destruction of a large environment.
- Exact frame-by-frame reproduction of anime footage.

## 12. Definition of done

A milestone is complete only when:
1. Its acceptance criteria are met.
2. Relevant automated tests pass.
3. The application can be launched and manually inspected where visual behavior is involved.
4. Reset/cleanup behavior is verified for any new animation lifecycle.
5. The implementation does not silently introduce scope from later milestones.
