---
time: 2026-12-28T21:45:22Z
agent: claude-code-dartonx-pc
task: T-0028
kind: complete
commits: db6fc8c
---

The Conductor boss: three node pairs with the 6 s pairing window (10 s Assisted), 8000 HP core, braceable rig sweeps, emitter fallback, boss checkpoint and 12 reinforcements, at the end of Level 2's stand-in waves. Shared boss code moved to ABossBase and UBossEffectsComponent.
Verified: 124/124 ETM tests, including no softlock at 70%, 50% and 20% accuracy and with every opening ignored for 5 minutes. PC autopilot finishes the campaign repeatedly with no errors; it needs one core opening (P-37). Android package built. Not yet played on the headset.
Remaining: Owner headset test. P-37 (core falls in one opening to strong play) needs a decision. Branch t-0028 is stacked on t-0026: merge t-0026 first. The full Level 2 schedule is T-0029.
