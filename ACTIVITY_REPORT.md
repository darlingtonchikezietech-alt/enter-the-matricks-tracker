# Activity Report

_Brief log of what happened, newest first. Generated from `tracking/reports/`. Add entries with `tools/agent.py log` or `complete`._

- **2026-12-31 15:00Z** · `claude-code-dartonx-pc` · T-0085 · _complete_ · commits: 8578298
  Damage prevented now includes attacks stopped before they land: lance, bomber pod and boss attacks (P-30). Shots at the failure panel no longer count for accuracy. Scores rise a little for good play.
  Verified: PC only: 140 of 140 automated tests, with RETRY and MAIN MENU pressed by real cannon shots after a loss. Autopilot Level 1 score 10295 before, 10745 now. Quest package builds (md5 7e2e9d2d3e425d6ab88e8d9dcea4125e), not installed.
  Remaining: One RETRY on the headset.
- **2026-12-31 14:46Z** · `claude-code-dartonx-pc` · T-0085 · _claim_
  Claimed T-0085: Damage prevented counts interrupted attacks (P-30), and RETRY is proven with a real shot
- **2026-12-31 14:44Z** · `owner` · T-0084 · _review_
  Approved. Owner approved in chat on 2026-12-31 after playing on Quest 3: "Everything works, approve all four". Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-31 14:44Z** · `owner` · T-0083 · _review_
  Approved. Owner approved in chat on 2026-12-31 after playing on Quest 3: "Everything works, approve all four". Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-31 14:44Z** · `owner` · T-0082 · _review_
  Approved. Owner approved in chat on 2026-12-31 after playing on Quest 3: "Everything works, approve all four". Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-31 14:44Z** · `owner` · T-0029 · _review_
  Approved. Owner approved in chat on 2026-12-31 after playing on Quest 3: "Everything works, approve all four". Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-29 00:59Z** · `claude-code-dartonx-pc` · T-0084 · _complete_ · commits: 90590f9
  docs/reports/M3/gate-evidence.md: what the M3 gate needs, what is met and what is open. The gate is not passed.
  Verified: Figures taken from the PC runs of 29 December 2026
  Remaining: One headset session, and the owner's decisions on T-0025 and T-0029.
- **2026-12-29 00:50Z** · `claude-code-dartonx-pc` · T-0084 · _claim_
  Claimed T-0084: M3 gate evidence collected so far
- **2026-12-29 00:50Z** · `claude-code-dartonx-pc` · T-0083 · _complete_ · commits: 676254b,db39d2a
  The title offers CONTINUE when a checkpoint is saved: back to it in either level, with the run's shots, retries and time. Losing a level shows why, with RETRY and MAIN MENU, instead of restarting by itself. A retry no longer keeps points from the lost attempt (losing used to raise the score). Branch t-0083 is stacked on t-0082 and t-0029: merge those first.
  Verified: PC only: 140 of 140 automated tests, two of them new and covering five restarts of the game. In the real game, killed twice while the autopilot played: the next start continued from Level 2's start, then from the Level 1 boss. Autopilot losing once in each of the 13 phases of both levels finished both. Quest package builds (md5 e7332fd7376940c0b6153c4104bcc7c0), not installed.
  Remaining: Nothing tried on a headset yet: closing and reopening the game there, reading and shooting the failure panel, four buttons on the title.
- **2026-12-29 00:27Z** · `claude-code-dartonx-pc` · T-0083 · _note_
  Correction to the task description: the practice range does not overwrite the saved checkpoint (its start is recorded before saving is connected). What did overwrite it is the autopilot (ETM.Soak), fixed in this task.
- **2026-12-29 00:27Z** · `claude-code-dartonx-pc` · T-0083 · _claim_
  Claimed T-0083: Continue a saved campaign from the title, and a failure screen with Retry and Main menu
- **2026-12-29 00:27Z** · `claude-code-dartonx-pc` · T-0082 · _complete_ · commits: 051859c
  Settings menu on the title and in the pause panel: 19 options over 4 pages, saved at once and applied to the level being played. Assisted, Standard and Veteran difficulty, aim assist and smoothing, toggle vent, swapped hands, seat height, reduced flash and the rest now work. Numbers are proposal P-39. Branch t-0082 is stacked on t-0029: merge t-0029 first.
  Verified: PC only: 138 of 138 automated tests; the autopilot finished both levels on Assisted, Standard and Veteran with no failure or error (57 enemies per level on Standard; 75 and 66 on Veteran). Quest package builds (md5 55124c0e2e6411495365635bad452706), not installed.
  Remaining: Nothing tried on a headset yet: the owner's playtest, the pause change (left stick click = settings, right = main menu), text size and comfort. P-39 needs the owner's decision. T-0037 keeps headset validation and final look.
- **2026-12-28 23:58Z** · `claude-code-dartonx-pc` · T-0082 · _claim_
  Claimed T-0082: Settings menu, and every bible section 11 option working (functional part of T-0037)
- **2026-12-28 23:56Z** · `claude-code-dartonx-pc` · T-0029 · _note_
  Owner's Quest 3 run of the 10-bomber build, 2026-12-29, by voice: 'Everything works'. No failures: Level 1 2:33 at 91%, Level 2 2:15 at 91%. Worn-headset frame rate (VrApi, 1 s samples, target 72): Level 1 average 72.5, lowest 68; Level 2 waves average 72.4, lowest 64 (one sample below 70); bomber wave lowest 72; Conductor lowest 72. Not yet approved; P-38 still open.
- **2026-12-28 23:45Z** · `claude-code-dartonx-pc` · T-0029 · _complete_ · commits: 5e4e2e2,8ae7b73
  Level 2 after the owner's first headset run: 10 Cradle Bombers instead of 4, in pairs from both sides, twice as fast, and their pods are one-shot weak points only once they glow.
  Verified: 130/130 automation tests; PC autopilot played the whole campaign six times with no failures (Level 2 in 1:31). Android package built. Owner's run of the previous build: no failures, Level 2 in 2:18 at 92%.
  Remaining: The new bombers are not yet played on a headset. Frame rate not measured. P-38 awaits the owner.
- **2026-12-28 23:45Z** · `claude-code-dartonx-pc` · T-0029 · _claim_
  Claimed T-0029: Level 2 full schedule + train gating (P-14)
- **2026-12-28 23:45Z** · `owner` · T-0029 · _review_
  Changes requested. Headset run 2026-12-29 (by voice): the bombers die off before they make it to the center and very few come out; 'yes, increase their number'. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 23:25Z** · `claude-code-dartonx-pc` · T-0029 · _complete_ · commits: 5e4e2e2
  Level 2's full schedule (39 enemies, then up to 12 reinforcements with the Conductor), a train that leaves one carriage per wave with the last held until the core falls, carriage counter, junction alarm, bombers the seated player can see and shoot. Also fixed: missiles and the lock could aim at an empty gap between an enemy's parts.
  Verified: 130/130 automation tests. PC autopilot played the whole campaign repeatedly with no errors or failures (Level 2 in 1:20 at 99% accuracy). Android package built.
  Remaining: Not yet played on a headset: difficulty, bomber visibility and frame rate with this many enemies are unchecked. P-38 awaits the owner.
- **2026-12-28 23:24Z** · `claude-code-dartonx-pc` · T-0029 · _note_
  Widened paths to the files the level needs. Proposed P-38 (Level 2 as built).
- **2026-12-28 22:59Z** · `claude-code-dartonx-pc` · T-0029 · _claim_
  Claimed T-0029: Level 2 full schedule + train gating (P-14)
- **2026-12-28 22:59Z** · `owner` · T-0081 · _review_
  Approved. Owner in chat, 28 Dec 2026: 'Approve, start Level 2' (question: 'Do you approve the longer bosses?'), after playing it on Quest 3. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 22:55Z** · `claude-code-dartonx-pc` · T-0081 · _note_
  Owner headset test, Quest 3, 28 Dec 2026 (build 0328d910): 'the game ran well. I like the length of the shooting. It's good.' Headset log: Gatebreaker 26 s (was 11 s), Conductor 29 s on the winning attempt (was 16 s). Level 1 2:53 at 86%, Level 2 1:28 at 67%, including one rig failure at the Conductor and a retry from the boss checkpoint that worked. No errors. Formal approval not yet given.
- **2026-12-28 22:31Z** · `claude-code-dartonx-pc` · T-0081 · _complete_ · commits: 49ad583
  Both boss cores lose at most half their health per opening and then shut. One setting on ABossBase.
  Verified: 125/125 ETM tests, including a hit of 100,000 damage on each core. PC autopilot (99% accuracy) finishes the campaign repeatedly with no errors and needs two openings on each boss. Android package built. Not yet played on the headset.
  Remaining: Owner headset test. Branch t-0081 is stacked on t-0028 and t-0026: merge in that order.
- **2026-12-28 22:23Z** · `claude-code-dartonx-pc` · T-0081 · _claim_
  Claimed T-0081: Bosses: each core opening takes at most half the core's health (P-37)
- **2026-12-28 22:23Z** · `owner` · T-0028 · _review_
  Approved. Owner in chat, 28 Dec 2026: 'Approve, longer bosses', after playing it on Quest 3. Accepts P-37, with a limit of half the core's health per opening for both bosses as a separate change. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-28 22:23Z** · `owner` · T-0026 · _review_
  Approved. Owner in chat, 28 Dec 2026: 'Approve, longer bosses' (question: 'Do you approve Level 1 and the Conductor?'), after playing it on Quest 3. Accepts P-36. Recorded on the owner's behalf by claude-code-dartonx-pc.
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

_192 older entries in `tracking/reports/`._
