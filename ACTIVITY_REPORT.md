# Activity Report

_Brief log of what happened, newest first. Generated from `tracking/reports/`. Add entries with `tools/agent.py log` or `complete`._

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
- **2026-12-26 21:51Z** · `claude-code-dartonx-pc` · T-0074 · _claim_
  Claimed T-0074: Bring the Gatebreaker out at the end of Level 1's stand-in waves
- **2026-12-26 21:50Z** · `claude-code-dartonx-pc` · T-0073 · _claim_
  Claimed T-0073: Missiles: five per arm, twice as fast, full reload when empty, a lock colour per arm
- **2026-12-26 21:50Z** · `claude-code-dartonx-pc` · T-0067 · _complete_ · commits: 68b163e
  GetAimPoint() returns the Gatebreaker's open core, chamber or node; lock, homing and reticle use it
  Verified: 106/106 automation tests on the combined local tree, incl. ETM.Bosses.Gatebreaker.MissilesHitTheOpenTarget
  Remaining: Owner to confirm against the boss in the headset
- **2026-12-26 21:34Z** · `claude-code-dartonx-pc` · T-0067 · _claim_
  Claimed T-0067: Missiles lock and home on the boss's open target instead of its immune hull
- **2026-12-26 21:34Z** · `owner` · T-0064 · _review_
  Approved. Owner in the headset, 2026-12-26, asked about missile speed and effects: 'the missile speed is okay right now... the effect is quite good too.' Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 21:07Z** · `claude-code-dartonx-pc` · T-0072 · _complete_ · commits: 77dd953
  In the grip scheme a held trigger always fires; the grip vents only while that hand's trigger is released. Cause confirmed from the headset log: grip at 1.00 for 12.6 s, five pulls, no shots.
  Verified: 105/105 automation tests on the combined local tree; new Router.TriggerBeatsGrip replays the headset case
  Remaining: Owner to confirm in the headset, and to approve the rule change to P-12 (bible sections 4 and 5 still say the grip blocks firing)
- **2026-12-26 21:05Z** · `claude-code-dartonx-pc` · T-0072 · _claim_
  Claimed T-0072: Trigger beats grip: a firm hold never stops a cannon from firing
- **2026-12-26 18:34Z** · `claude-code-dartonx-pc` · T-0071 · _complete_ · commits: f24da2a
  Each cannon shows OVERHEAT with seconds left, VENTING or BLOCKED; the log records those and every trigger press and release with analog values.
  Verified: 104/104 automation tests on the combined local tree; new GunSaysWhyItIsSilent covers overheat and venting. BLOCKED and the trigger log lines have no test
  Remaining: The cause of the right gun stopping in the headset is not confirmed yet: needs a run with this build and its log
- **2026-12-26 18:29Z** · `claude-code-dartonx-pc` · T-0071 · _claim_
  Claimed T-0071: Each cannon shows why it is not firing: overheated with a countdown, venting, or blocked
- **2026-12-26 18:23Z** · `claude-code-dartonx-pc` · T-0070 · _complete_ · commits: 00bad44
  Objective line starts blank instead of showing the engine's default Text.
  Verified: Builds; 103/103 automation tests on the combined local tree. No test checks the blank label itself
  Remaining: Owner to confirm in the headset
- **2026-12-26 18:22Z** · `claude-code-dartonx-pc` · T-0070 · _claim_
  Claimed T-0070: HUD: remove the stray word Text from the rig frame
- **2026-12-26 18:22Z** · `claude-code-dartonx-pc` · T-0069 · _complete_ · commits: 10496b4
  Siphons climb onto the junction equipment to latch (LatchRange 180 -> 60 cm), so a draining Siphon is in view and in reach of both cannons.
  Verified: 103/103 automation tests on the combined local tree; new Siphon.LatchesInView did not pass with the old range and passes with the new one, for three lanes in both arenas' equipment boxes
  Remaining: Owner to confirm in the headset
- **2026-12-26 18:19Z** · `claude-code-dartonx-pc` · T-0069 · _claim_
  Claimed T-0069: Siphons latch on top of the junction, in view, instead of hidden behind it
- **2026-12-26 18:07Z** · `claude-code-dartonx-pc` · T-0068 · _complete_ · commits: 4bf69c8
  HUD shows ! DRAIN with an edge arrow on every latched Siphon until it is staggered or killed; ranks after incoming attacks and leaves secondary text alone.
  Verified: 102/102 automation tests incl. new ETM.UI.Presenter.DrainKeepsAWarning, run on the combined local tree (main + T-0064 + T-0067), not on this branch alone
  Remaining: Owner to confirm in the headset that a POWER drain can now be traced
- **2026-12-26 18:06Z** · `claude-code-dartonx-pc` · T-0068 · _claim_
  Claimed T-0068: HUD keeps a warning on Siphons while they drain the objective
- **2026-12-26 18:01Z** · `claude-code-dartonx-pc` · T-0060 · _complete_ · commits: bfaa875
  balance_sim.py models the missile pods. Boss cores take 2 openings at 70% accuracy, so the 2-3 target holds. If every homing missile hits, an interrupted Gatebreaker opening can kill the core in one; 250 direct would fix it. Numbers left at 300 for the owner to decide.
  Verified: balance_sim.py --check exits 0; agent.py validate ok
  Remaining: Owner decision: keep 300 direct damage or lower to 250 (after the T-0065 playtest)

_127 older entries in `tracking/reports/`._
