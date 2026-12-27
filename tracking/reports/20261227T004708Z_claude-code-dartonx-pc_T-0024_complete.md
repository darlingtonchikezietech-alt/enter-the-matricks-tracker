---
time: 2026-12-27T00:47:08Z
agent: claude-code-dartonx-pc
task: T-0024
kind: complete
commits: e15bf87
---

Tools/Perf/perf_capture.py: one command records CPU and GPU p95, missed frames, memory and heat over USB, checks them against bible section 14 and writes a report. --soak runs 30 minutes with ETM.Soak, an in-game autopilot that plays the campaign on a loop.
Verified: 106 of 106 ETM tests; 9 of 9 tool tests; autopilot finished 44 levels in a row on the PC with no errors; the tool reads a real Unreal per-frame file. NOT yet run against the headset
Remaining: First real headset run and the 30-minute soak (owner asked to skip headset tests tonight). Whether the Quest reports per-frame GPU time is unknown until then; the tool falls back to the headset's once-a-second figure
