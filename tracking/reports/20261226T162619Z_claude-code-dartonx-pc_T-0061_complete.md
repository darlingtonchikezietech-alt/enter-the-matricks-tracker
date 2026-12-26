---
time: 2026-12-26T16:26:19Z
agent: claude-code-dartonx-pc
task: T-0061
kind: complete
commits: 837f62d
---

UMissileLockComponent per cannon (rig LeftMissileLock/RightMissileLock): 4 degree aim cone, 60 m, line of sight blocked by world only; lock after 0.5 s, holds through <0.3 s wobble, breaks after 0.3 s off target, clears when the target dies. GetLockedTarget, GetLockProgress (reticle), OnLockChanged.
Verified: 93/93 automation tests incl. new ETM.Weapons.MissileLock.Rules and .Component (cone, range, wall, kill)
Remaining: Nothing visible in the headset until the missile (T-0062) and the reticle (T-0063)
