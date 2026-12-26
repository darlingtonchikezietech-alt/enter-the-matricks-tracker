---
time: 2026-12-26T17:29:08Z
agent: claude-code-dartonx-pc
task: T-0062
kind: complete
commits: f0a5b28
---

UMissilePodComponent per arm (2 missiles, 1 per 7 s, independent of heat, fire with one left) launches AETMMissile: 25 m/s sweeps, homes on the arm's lock at 150 deg/s or flies straight, detonates on impact or at 60 m; 300 direct (weak x2, armour/immune as cannon), 120 splash linear to 3 m on other enemies; never damages rig or objective. Placeholder blast.
Verified: 96/96 automation tests incl. new ETM.Weapons.Missile.Rules, .Flight (straight, homing onto a locked target 20 deg off, 60 m air burst, reload) and .Splash (direct 300 only, neighbour splash, 5 m untouched, objective untouched, near-miss floor splash)
Remaining: Not fireable in the headset until B/Y input and HUD (T-0063); launch, trail and blast presentation is T-0064; numbers await the balance check (T-0060)
