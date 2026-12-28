# Activity Report

_Brief log of what happened, newest first. Generated from `tracking/reports/`. Add entries with `tools/agent.py log` or `complete`._

- **2026-12-28 22:22Z** · `claude-code-dartonx-pc` · T-0028 · _note_
  Owner headset test, Quest 3, 28 Dec 2026 (build 2e52e78f): 'I've tested the game. Everything went well.' Headset log: Level 1 2:26 at 93% accuracy, Level 2 0:59 at 75%, no failures, no errors. The Conductor lasted 16 s and fell in its 2nd core opening; node pair 3 and the sweep emitter were not seen. The Gatebreaker lasted 11 s and fell in its 1st opening. Evidence for P-37. Approval not yet given.
- **2026-12-28 21:45Z** · `claude-code-dartonx-pc` · T-0028 · _complete_ · commits: db6fc8c
  The Conductor boss: three node pairs with the 6 s pairing window (10 s Assisted), 8000 HP core, braceable rig sweeps, emitter fallback, boss checkpoint and 12 reinforcements, at the end of Level 2's stand-in waves. Shared boss code moved to ABossBase and UBossEffectsComponent.
  Verified: 124/124 ETM tests, including no softlock at 70%, 50% and 20% accuracy and with every opening ignored for 5 minutes. PC autopilot finishes the campaign repeatedly with no errors; it needs one core opening (P-37). Android package built. Not yet played on the headset.
  Remaining: Owner headset test. P-37 (core falls in one opening to strong play) needs a decision. Branch t-0028 is stacked on t-0026: merge t-0026 first. The full Level 2 schedule is T-0029.
- **2026-12-28 21:27Z** · `claude-code-dartonx-pc` · T-0028 · _claim_
  Claimed T-0028: Conductor boss incl. pairing reset (P-07), rig sweep (P-08), emitter fallback (P-06)
- **2026-12-28 21:27Z** · `claude-code-dartonx-pc` · T-0026 · _complete_ · commits: dfa1397,33cf8ff
  Full Level 1: 51 enemies in the storyboard's eight phases, weapons check, midpoint repair, checkpoints, railway power capped at 90% until the Gatebreaker falls. After the first headset run, waiting in cleared rooms was removed at the owner's request (P-36).
  Verified: 118/118 ETM tests. PC autopilot plays the campaign end to end twice. Owner played both builds on Quest 3 on 28 Dec 2026: first run 5:13 ('a bit slow'), second run 3:01, no failures, boss core opened twice; owner: 'Everything went well. It's good enough, so we can go ahead with the next step.'
  Remaining: P-36 waits for the owner. The level is about 3 minutes against the 10-minute storyboard. Performance with Bulwarks and Lance Walkers on the headset was not measured. Voices are placeholders.
- **2026-12-28 20:19Z** · `claude-code-dartonx-pc` · T-0026 · _claim_
  Claimed T-0026: Level 1 full schedule (51 enemies, timeline, gating P-14)
- **2026-12-28 19:20Z** · `claude-code-dartonx-pc` · T-0080 · _complete_ · commits: df4fc5a
  Owner's 11 visual techniques recorded with their Quest versions and where each fits this game; art tasks T-0034 and T-0035 now require the guide.
  Verified: Tracker validates; engine settings named in the guide checked against game main. Document only: no technique has been built or measured.
  Remaining: Apply during art work
- **2026-12-28 19:20Z** · `claude-code-dartonx-pc` · T-0080 · _claim_
  Claimed T-0080: Quest visual techniques guide, linked to the art tasks
- **2026-12-28 11:42Z** · `claude-code-dartonx-pc` · T-0025 · _release_
  Evidence in docs/reports/M2/gate-evidence.md. 72 Hz met on Quest 3. Weapon feel still needs testers other than the owner, or an owner decision to go ahead without them.
- **2026-12-28 11:42Z** · `claude-code-dartonx-pc` · T-0025 · _claim_
  Claimed T-0025: M2 gate: vertical slice validated on hardware
- **2026-12-28 11:42Z** · `claude-code-dartonx-pc` · T-0065 · _complete_ · commits: 060cf56
  Missile playtest report: the owner completed both levels with missiles on Quest 3; speed, reload, pod size, lock colours and launch sound were changed on request and played again.
  Verified: Device log of 27 Dec (both levels completed) and the owner's comments in chat
  Remaining: Boss balance with missiles watched in later playtests; only one player so far
- **2026-12-28 11:42Z** · `claude-code-dartonx-pc` · T-0065 · _claim_
  Claimed T-0065: Headset playtest of the guided missiles on Quest 3
- **2026-12-28 11:41Z** · `owner` · T-0079 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0078 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0071 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0070 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0069 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0068 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0066 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:41Z** · `owner` · T-0060 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:40Z** · `owner` · T-0049 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:40Z** · `owner` · T-0032 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 11:40Z** · `owner` · T-0024 · _review_
  Approved. Owner approved in chat on 28 Dec 2026 ('Approve all eleven'). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 18:49Z** · `claude-code-dartonx-pc` · T-0066 · _note_
  72 Hz with the colours, over a full run: 30-minute soak on a Quest 3, 27 Dec 19:18-19:48 (APK md5 fd2e9cd3): PASS. CPU p95 5.36 ms, GPU p95 6.63 ms (one average a second), 72 Hz, missed frames 0.68%, peak memory 699 MB, growth 3.2 MB, no throttling (chip 64.0 C, skin 42.9 C), no crash, 40 levels played by the autopilot. On a desk, not worn.
- **2026-12-27 18:48Z** · `claude-code-dartonx-pc` · T-0024 · _note_
  30-minute soak on a Quest 3, 27 Dec 19:18-19:48 (APK md5 fd2e9cd3): PASS. CPU p95 5.36 ms, GPU p95 6.63 ms (one average a second), 72 Hz, missed frames 0.68%, peak memory 699 MB, growth 3.2 MB, no throttling (chip 64.0 C, skin 42.9 C), no crash, 40 levels played by the autopilot. On a desk, not worn.
- **2026-12-27 18:48Z** · `claude-code-dartonx-pc` · T-0079 · _complete_ · commits: 844195c
  CPU time no longer counts the wait for the headset's next frame; a locked headset is reported and the run starts once it is unlocked.
  Verified: 10 of 10 tool tests; game thread 3.2 ms by the tool against 3.0 ms by the kernel. 30-minute soak on a Quest 3, 27 Dec 19:18-19:48 (APK md5 fd2e9cd3): PASS. CPU p95 5.36 ms, GPU p95 6.63 ms (one average a second), 72 Hz, missed frames 0.68%, peak memory 699 MB, growth 3.2 MB, no throttling (chip 64.0 C, skin 42.9 C), no crash, 40 levels played by the autopilot. On a desk, not worn.
  Remaining: Draw calls are not counted by this build; a run with the headset worn is still to do
- **2026-12-27 18:17Z** · `claude-code-dartonx-pc` · T-0079 · _claim_
  Claimed T-0079: Performance tool: do not count waiting for the headset as CPU work; wait at the lock screen
- **2026-12-27 09:22Z** · `claude-code-dartonx-pc` · T-0024 · _note_
  Level 1 start dip to 55-58 fps on Quest 3: caused by the 0.19 s blocking map load while the fade is at full; no frames lost during play in the owner's 27 Dec run (levels 1 and 2 completed). No fix needed. The first perf trial did not record: the headset was at its lock screen; the owner must unlock it first.
- **2026-12-27 09:08Z** · `claude-code-dartonx-pc` · T-0078 · _complete_ · commits: c794a72, 21bbc0f, 3e68c0c
  Cannon shots and the missile launch use the owner's own files, tuned for headset speakers; held fire goes round four takes cut from the burst. Placeholder sounds for blasts and overheating; lock, dry-fire and boss warning pings are louder.
  Verified: 114 of 114 ETM tests on the combined local tree; 80-85% of the owner's sounds is above 300 Hz; both cannons held mix to 0.82 of full scale
  Remaining: Owner to hear it in the headset. Confirm the rights to the three supplied files before release
- **2026-12-27 09:08Z** · `claude-code-dartonx-pc` · T-0078 · _claim_
  Claimed T-0078: Louder placeholder sounds for shots, missiles, blasts and overheating, made for headset speakers
- **2026-12-27 09:08Z** · `owner` · T-0078 · _review_
  Changes requested. Owner supplied their own laser sounds (single shot and burst) in chat and asked to use them for the cannon fire. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 09:03Z** · `claude-code-dartonx-pc` · T-0078 · _complete_ · commits: c794a72, 21bbc0f
  New placeholder sounds for shots, blasts and overheating; the missile launch is the owner's own file, cut to 1.7 s and tuned for headset speakers; lock, dry-fire and boss warning pings are louder.
  Verified: 114 of 114 ETM tests on the combined local tree; launch sound has 85% of its energy above 300 Hz; Android package builds
  Remaining: Owner to hear the tuned launch in the headset. The launch file's label gives its origin as unknown: confirm the rights before release
- **2026-12-27 09:03Z** · `claude-code-dartonx-pc` · T-0078 · _claim_
  Claimed T-0078: Louder placeholder sounds for shots, missiles, blasts and overheating, made for headset speakers
- **2026-12-27 09:03Z** · `owner` · T-0078 · _review_
  Changes requested. Owner supplied their own missile sound in chat and asked to fine-tune it and use it for the launch. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 07:45Z** · `claude-code-dartonx-pc` · T-0032 · _note_
  Correction to the result: RIG-6's lines went up by 5 to 10 dB and Mara's by 2 to 7 dB, not 5 to 10 for every line.
- **2026-12-27 07:45Z** · `claude-code-dartonx-pc` · T-0078 · _complete_ · commits: c794a72
  New synthesised placeholder sounds for shots, missile launches, blasts and overheating replace a pitched-down test tone; lock, dry-fire and boss warning pings are louder.
  Verified: 114 of 114 ETM tests on the combined local tree; 68-86% of each sound is above 300 Hz; mix of both guns, five blasts measured offline; Android package contains all four sounds
  Remaining: Not heard in the headset yet
- **2026-12-27 07:45Z** · `claude-code-dartonx-pc` · T-0032 · _complete_ · commits: 9ecf0c9, 4277698
  40 short lines for Mara and RIG-6 with labelled subtitles, one voice at a time. After the owner's headset test every line is levelled to about -14 dB (5-10 dB louder), and other sound drops to 55% while a line plays.
  Verified: 114 of 114 ETM tests on the combined local tree; all 40 recordings measured at -14.0 to -14.4 dB with no clipping; Android package builds
  Remaining: Owner to judge the new loudness in the headset. Recordings use Windows' built-in voices: replace before release
- **2026-12-27 07:40Z** · `claude-code-dartonx-pc` · T-0078 · _claim_
  Claimed T-0078: Louder placeholder sounds for shots, missiles, blasts and overheating, made for headset speakers
- **2026-12-27 07:40Z** · `claude-code-dartonx-pc` · T-0032 · _claim_
  Claimed T-0032: Placeholder VO (Mara, RIG-6) and subtitles with speaker labels
- **2026-12-27 07:40Z** · `owner` · T-0032 · _review_
  Changes requested. Owner, by voice after a headset test: the spoken hints (gun empty, press the vent) are helpful, but the volume is very low; turn it up. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 01:12Z** · `claude-code-dartonx-pc` · T-0032 · _complete_ · commits: 9ecf0c9
  40 short lines for Mara and RIG-6, triggered by the game; labelled subtitles on the rig frame (size and on/off settings work); one voice at a time; required lines hold a phase open (P-13); other sound drops to 40% while a line plays.
  Verified: 113 of 113 ETM tests, 4 new, on the combined local tree; autopilot played both levels repeatedly on the PC and the story lines came in order; Android package builds with the recordings
  Remaining: Not heard or seen in the headset: loudness, ducking by ear and the subtitle position need the owner. Recordings use Windows' built-in voices: replace before release

_166 older entries in `tracking/reports/`._
