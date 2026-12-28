# Visual techniques on Quest

The owner's list of 28 December 2026, to apply when needed. It came from a jungle cabin scene; the last column says where each technique fits this game. Read it before any environment, enemy, boss or effects art (T-0034, T-0035).

Gameplay and systems come first (owner, 27 December 2026). This guide does not start art work early.

| # | Technique | On Quest | Fit | Where it fits in this game |
|---|---|---|---|---|
| 1 | Displacement mapping | Bake cracks into a normal map; model only the big ones | Adapt | Breached walls, blast door damage, folded alien plates |
| 2 | Fractal trees | Generate 3 to 5 offline, reduce them, then instance them with LODs | Good | No trees in either arena. Same method for cable runs, pipes and rubble |
| 3 | Alpha masking | Works, but overlapping layers are costly. Cut the mesh close to the shape | Careful | Grilles, torn mesh, hanging cables. Keep them out of the enemy lanes |
| 4 | Procedural textures | Make them in Blender or Substance, then bake to textures | Good | Welded steel, rust, worn ceramic, alien mineral plates |
| 5 | Soft shadows | Bake into lightmaps | Great | Both arenas |
| 6 | Ambient occlusion | Bake it; skip the real-time version | Great | Both arenas, rig frame, enemy textures |
| 7 | Planar reflection | Skip: it draws the scene again. Use a reflection capture | Replace | Wet floor, polished metal, porcelain cores |
| 8 | Flow map | Cheap: it only shifts a texture | Great | Power channels, coolant, energy inside the furnace core |
| 9 | Particles | Small Niagara effects, with few large see-through sprites | Good | Sparks, vent steam, debris. Reuse them from a pool |
| 10 | Volumetric lighting | Simple distance fog plus a few fake light-beam cards | Replace | Emergency lamps, dust in the blast door light |
| 11 | Bloom | Skip the full-screen effect. Put a soft glow sprite on each light | Replace | Amber lamps, cyan indicators, weak points |

## Rules that come first

- The bible wins if this guide disagrees (sections 12 and 14).
- Whole scene: about 120 draw calls and 300,000 triangles at most.
- Glow sprites, light-beam cards, particles and masked meshes all add overdraw, the first thing the bible says to cut. Add them a few at a time.
- Attack warnings and weak points stay the clearest things in view. Decoration never glows brighter than they do.

## Already set in the game

`Config/DefaultEngine.ini` already has bloom, real-time ambient occlusion, mobile screen-space reflections, Nanite and mobile HDR off, and 4x MSAA on. Nothing needs changing to follow this list. Do not turn those effects back on for looks.

## Before accepting art made this way

1. Look at it in the headset at combat distance.
2. Run `Tools/Perf/perf_capture.py` (game repo) before and after; the budgets must still pass.
3. Say in the task which techniques were used.
