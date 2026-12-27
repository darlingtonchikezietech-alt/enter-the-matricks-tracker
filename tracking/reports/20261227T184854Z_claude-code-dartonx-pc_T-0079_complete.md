---
time: 2026-12-27T18:48:54Z
agent: claude-code-dartonx-pc
task: T-0079
kind: complete
commits: 844195c
---

CPU time no longer counts the wait for the headset's next frame; a locked headset is reported and the run starts once it is unlocked.
Verified: 10 of 10 tool tests; game thread 3.2 ms by the tool against 3.0 ms by the kernel. 30-minute soak on a Quest 3, 27 Dec 19:18-19:48 (APK md5 fd2e9cd3): PASS. CPU p95 5.36 ms, GPU p95 6.63 ms (one average a second), 72 Hz, missed frames 0.68%, peak memory 699 MB, growth 3.2 MB, no throttling (chip 64.0 C, skin 42.9 C), no crash, 40 levels played by the autopilot. On a desk, not worn.
Remaining: Draw calls are not counted by this build; a run with the headset worn is still to do
