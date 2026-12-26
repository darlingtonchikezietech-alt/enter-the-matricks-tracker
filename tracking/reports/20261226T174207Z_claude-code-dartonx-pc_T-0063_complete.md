---
time: 2026-12-26T17:42:07Z
agent: claude-code-dartonx-pc
task: T-0063
kind: complete
commits: c628f04
---

Router maps B to the right pod and Y to the left in both schemes (once per press); B/Y confirm only while SetInteractionPromptActive is on; paused they drive only the pause panel. Rig FireMissile(bLeft). UMissileHudComponent: MSL count + reload countdown on each housing, world-space lock reticle that closes and reads [LOCK].
Verified: 98/98 automation tests incl. new ETM.Input.Router.MissileButtons (both schemes, prompt, held-through changes, pause) and ETM.UI.Hud.Missiles (count, countdown, reticle closing, LOCK, target death); existing confirm test now sets a prompt
Remaining: Headset check of B/Y and the reticle; lock haptic, launch flash, trail and blast are T-0064
