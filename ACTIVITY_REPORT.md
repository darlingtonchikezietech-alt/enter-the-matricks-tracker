# Activity Report

_Brief log of what happened, newest first. Generated from `tracking/reports/`. Add entries with `tools/agent.py log` or `complete`._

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
- **2026-12-27 00:55Z** · `claude-code-dartonx-pc` · T-0032 · _claim_
  Claimed T-0032: Placeholder VO (Mara, RIG-6) and subtitles with speaker labels
- **2026-12-27 00:54Z** · `claude-code-dartonx-pc` · T-0049 · _complete_ · commits: 0d3991a
  One shared FETMTestWorld (Source/ETM/Tests/ETMTestWorld.h) replaces ten copies and collects garbage after each world; tests on the engine's own wrapper do the same.
  Verified: 109 of 109 twice in a row on the combined local tree; the 'exceeds the budget' warning went from 2 lines to 0
  Remaining: Four test files on branches not merged yet (T-0024, T-0068, T-0069, T-0071) still use the old way; switch them once merged
- **2026-12-27 00:49Z** · `claude-code-dartonx-pc` · T-0049 · _claim_
  Claimed T-0049: Test worlds: run garbage collection after destroying them, so reserved GPU memory stops climbing during the test run
- **2026-12-27 00:47Z** · `claude-code-dartonx-pc` · T-0024 · _complete_ · commits: e15bf87
  Tools/Perf/perf_capture.py: one command records CPU and GPU p95, missed frames, memory and heat over USB, checks them against bible section 14 and writes a report. --soak runs 30 minutes with ETM.Soak, an in-game autopilot that plays the campaign on a loop.
  Verified: 106 of 106 ETM tests; 9 of 9 tool tests; autopilot finished 44 levels in a row on the PC with no errors; the tool reads a real Unreal per-frame file. NOT yet run against the headset
  Remaining: First real headset run and the 30-minute soak (owner asked to skip headset tests tonight). Whether the Quest reports per-frame GPU time is unknown until then; the tool falls back to the headset's once-a-second figure
- **2026-12-27 00:47Z** · `claude-code-dartonx-pc` · T-0066 · _complete_ · commits: 14e079a 5f9dd82 
  Both arenas use the shared greybox colour palette, glowing accents and tinted sky (merged in PR 32).
  Verified: Level layout tests pass in the full run (106 of 106 on 2026-12-27); owner played both levels in the headset with the colours
  Remaining: 72 Hz with the colours is not yet measured over a full run: Tools/Perf/perf_capture.py (T-0024) will show it
- **2026-12-27 00:47Z** · `claude-code-dartonx-pc` · T-0060 · _note_
  Reworked after T-0073/T-0076 changed the pods; the first acceptance line now names the current pods. The 2-3 openings goal is not met with missiles: owner to decide.
- **2026-12-27 00:30Z** · `claude-code-dartonx-pc` · T-0024 · _claim_
  Claimed T-0024: Performance capture tooling + 30-minute soak script
- **2026-12-27 00:20Z** · `owner` · T-0077 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0076 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0075 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0074 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0073 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0072 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0067 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-27 00:20Z** · `owner` · T-0063 · _review_
  Approved. Owner approved in chat on 2026-12-27 after playing the build in the headset. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 22:08Z** · `claude-code-dartonx-pc` · T-0077 · _complete_ · commits: edaeba2
  Furnace: warning, glow, rising pings and a fireball that arrives as the damage lands. Artillery: warning, barrel, arcing shell. Interrupts burst the shot. Death: a chain of explosions, then one large blast, and the results panel waits for it. Damage, timing and health unchanged.
  Verified: 108/108 automation tests on the combined local tree, including new Gatebreaker.AttacksAndDeathAreSeen
  Remaining: Owner to judge the look in the headset. Stacked on t-0074 and t-0067: merge those first. Placeholder shapes and tones until T-0034 and T-0036.
- **2026-12-26 22:04Z** · `claude-code-dartonx-pc` · T-0077 · _claim_
  Claimed T-0077: Gatebreaker: visible attacks and death explosion
- **2026-12-26 22:02Z** · `claude-code-dartonx-pc` · T-0076 · _complete_ · commits: c7a1b38
  The whole pod comes back 4 s after the last shot while some are left, or 5 s after running empty. Every shot restarts the wait.
  Verified: 107/107 automation tests on the combined local tree
  Remaining: Owner to try it in the headset. Stacked on t-0073: merge that first. Bible P-35 still says 7 s for each missile.
- **2026-12-26 21:59Z** · `claude-code-dartonx-pc` · T-0076 · _claim_
  Claimed T-0076: Full missile reload in 5 seconds
- **2026-12-26 21:58Z** · `claude-code-dartonx-pc` · T-0075 · _complete_ · commits: 6936be4
  Pause panel: a thumbstick click asks 'go to main menu?', a second click leaves; any other choice goes back. The world stays paused until the title loads and an abandoned level records no result.
  Verified: 107/107 automation tests on the combined local tree, including new Interruptions.PauseToMainMenu
  Remaining: Owner to try it in the headset. Stacked on t-0072: merge that first.
- **2026-12-26 21:57Z** · `claude-code-dartonx-pc` · T-0075 · _claim_
  Claimed T-0075: Main menu option on the pause panel
- **2026-12-26 21:52Z** · `claude-code-dartonx-pc` · T-0074 · _complete_ · commits: b89af42
  Level 1's stand-in waves now end with the Gatebreaker at the centre entrance: up to 3 adds at a time, retry from the boss, its death completes the level
  Verified: 106/106 automation tests on the combined local tree, incl. new ETM.Level1.GatebreakerEndsTheLevel
  Remaining: Owner to fight it in the headset; core health stays 6500 until then
- **2026-12-26 21:52Z** · `claude-code-dartonx-pc` · T-0073 · _complete_ · commits: 90a8a4c
  Five missiles per arm at 50 m/s (turn 300 deg/s); one back every 7 s while some are left, all five 10 s after running empty; cyan L and magenta R locks matching the gun labels
  Verified: 106/106 automation tests on the combined local tree; owner confirmed homing and speed in the headset
  Remaining: Owner to check the full reload and lock colours in the headset. Boss core health with 5 missiles needs an owner decision; the bible table and balance_sim still say 2 missiles, 25 m/s

_143 older entries in `tracking/reports/`._
