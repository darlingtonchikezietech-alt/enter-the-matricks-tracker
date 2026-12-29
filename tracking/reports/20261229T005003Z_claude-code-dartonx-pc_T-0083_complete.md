---
time: 2026-12-29T00:50:03Z
agent: claude-code-dartonx-pc
task: T-0083
kind: complete
commits: 676254b,db39d2a
---

The title offers CONTINUE when a checkpoint is saved: back to it in either level, with the run's shots, retries and time. Losing a level shows why, with RETRY and MAIN MENU, instead of restarting by itself. A retry no longer keeps points from the lost attempt (losing used to raise the score). Branch t-0083 is stacked on t-0082 and t-0029: merge those first.
Verified: PC only: 140 of 140 automated tests, two of them new and covering five restarts of the game. In the real game, killed twice while the autopilot played: the next start continued from Level 2's start, then from the Level 1 boss. Autopilot losing once in each of the 13 phases of both levels finished both. Quest package builds (md5 e7332fd7376940c0b6153c4104bcc7c0), not installed.
Remaining: Nothing tried on a headset yet: closing and reopening the game there, reading and shooting the failure panel, four buttons on the title.
