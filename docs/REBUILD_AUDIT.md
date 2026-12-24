# AMIR EMPIRE — Rebuild Audit
Date: 2026-12-24
Branch: main

This audit is based on the current `index.html`, browser smoke workflow, and test source. It is not a claim that the game is complete.

## Confirmed gaps

1. **Opening cinematic:** no throne scene, royal assistant, cape placement, camera choreography, fade, or loading transition is implemented.
2. **King character:** the current code contains a hand-built geometric fallback. The imported GLB is optional; when loading fails, the fallback is used. Only one clip whose name matches walk/run/move is selected. There is no confirmed full idle/walk/run/turn/stand/sit state machine.
3. **NPCs:** the runtime downloads one Barkeep GLB and clones it 16 times. This does not meet the requirement for distinct citizens, merchants, guards, and servants. The code only starts one idle/relaxed clip per clone. If download fails, geometric fallback NPCs are generated.
4. **Market environment:** buildings, stalls, gate, and palace are largely assembled from primitive Three.js geometries. This does not meet the requested detailed, asset-based medieval environment.
5. **NPC behavior:** no complete role-specific behavior system is present for merchants, guards, citizens, or royal recognition/bowing.
6. **Settings:** the UI offers Low/Medium/High, not Ultra. Volume is stored but no audio system applies it.
7. **Character screen:** it displays text only; there is no rotatable 3D character preview or actual character selection.
8. **Exit:** the action only tells the player to close the browser tab.
9. **Persistence:** three localStorage slots exist, but this is local browser storage, not cloud synchronization. Save reliability across browsers/devices is not provided.
10. **Testing:** the current smoke test checks menu startup, GLB loading, NPC count/mesh count, and keyboard movement. It does not validate mobile touch controls, collision coverage, save/load, settings application, character animations, NPC behaviors, or the opening cinematic.

## Rebuild order

- P0: stabilize asset loading and remove silent primitive fallbacks for required hero/NPC assets; show clear loading/error states.
- P1: replace the hero with a verified rigged character and implement an animation state machine with validated clips.
- P2: use multiple licensed humanoid assets for distinct NPC roles; implement role-based idle, walk, work, guard, and bow behaviors.
- P3: replace primitive market architecture with detailed licensed modular environment assets and proper collision proxies.
- P4: implement the opening cinematic and connect it to New Game.
- P5: complete settings (Ultra, audio engine, sensitivity) and the rotatable character viewer.
- P6: add mobile browser tests and functional tests for saves, settings, collision, camera, NPC behavior, and cinematic flow.

## Acceptance rule

A feature is complete only after its runtime behavior is demonstrated in browser automation and the relevant test is committed. A passing smoke test is not proof of overall game quality.