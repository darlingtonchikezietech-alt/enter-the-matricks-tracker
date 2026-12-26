# Activity Report

_Brief log of what happened, newest first. Generated from `tracking/reports/`. Add entries with `tools/agent.py log` or `complete`._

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
- **2026-12-26 17:59Z** · `claude-code-dartonx-pc` · T-0060 · _claim_
  Claimed T-0060: P-35 balance: add missile pods to balance_sim.py and confirm boss cores still take 2-3 exposures
- **2026-12-26 17:59Z** · `claude-code-dartonx-pc` · T-0064 · _complete_ · commits: 1a10e7f
  UMissileFeedbackComponent per arm: launcher pod with recoil, launch flash, launch/lock/empty haptics and tones; HUD reads EMPTY; missile glows with a pooled puff trail and a fireball blast with boom; fixed missile body flying upright.
  Verified: 100/100 automation tests incl. new ETM.Weapons.Missile.Feedback (flash, recoil, haptics per hand, dry fire, lock pulse, camera unmoved) and .Trail
  Remaining: Not yet seen in the headset: readability at 5-45 m, loudness, and 72 Hz with effects need the owner's test
- **2026-12-26 17:54Z** · `claude-code-dartonx-pc` · T-0064 · _claim_
  Claimed T-0064: Missile feedback: launch flash and pod recoil, trail, explosion, launch haptic and placeholder audio
- **2026-12-26 17:42Z** · `claude-code-dartonx-pc` · T-0063 · _complete_ · commits: c628f04
  Router maps B to the right pod and Y to the left in both schemes (once per press); B/Y confirm only while SetInteractionPromptActive is on; paused they drive only the pause panel. Rig FireMissile(bLeft). UMissileHudComponent: MSL count + reload countdown on each housing, world-space lock reticle that closes and reads [LOCK].
  Verified: 98/98 automation tests incl. new ETM.Input.Router.MissileButtons (both schemes, prompt, held-through changes, pause) and ETM.UI.Hud.Missiles (count, countdown, reticle closing, LOCK, target death); existing confirm test now sets a prompt
  Remaining: Headset check of B/Y and the reticle; lock haptic, launch flash, trail and blast are T-0064
- **2026-12-26 17:36Z** · `claude-code-dartonx-pc` · T-0063 · _claim_
  Claimed T-0063: Missile input and HUD: B/Y fire the right/left pod, pod count and lock reticle on the HUD
- **2026-12-26 17:36Z** · `owner` · T-0062 · _review_
  Approved. Owner answered 'Yeah, man.' in chat on 2026-12-26 when asked whether they approve the guided missile. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 17:30Z** · `claude-code-dartonx-pc` · T-0066 · _claim_
  Claimed T-0066: Greybox colour and lighting pass for Levels 1 and 2 (readable placeholder look before final art)
- **2026-12-26 17:29Z** · `claude-code-dartonx-pc` · T-0062 · _complete_ · commits: f0a5b28
  UMissilePodComponent per arm (2 missiles, 1 per 7 s, independent of heat, fire with one left) launches AETMMissile: 25 m/s sweeps, homes on the arm's lock at 150 deg/s or flies straight, detonates on impact or at 60 m; 300 direct (weak x2, armour/immune as cannon), 120 splash linear to 3 m on other enemies; never damages rig or objective. Placeholder blast.
  Verified: 96/96 automation tests incl. new ETM.Weapons.Missile.Rules, .Flight (straight, homing onto a locked target 20 deg off, 60 m air burst, reload) and .Splash (direct 300 only, neighbour splash, 5 m untouched, objective untouched, near-miss floor splash)
  Remaining: Not fireable in the headset until B/Y input and HUD (T-0063); launch, trail and blast presentation is T-0064; numbers await the balance check (T-0060)
- **2026-12-26 17:21Z** · `claude-code-dartonx-pc` · T-0062 · _claim_
  Claimed T-0062: Guided missile: pod with 2 missiles per arm, homing or straight flight, impact explosion with splash, 7 s auto reload
- **2026-12-26 17:21Z** · `owner` · T-0061 · _review_
  Approved. Owner merged PRs 27-29 and said in chat 'Yes, do that' to approving the lock-on and starting the missile, 2026-12-26. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 16:26Z** · `claude-code-dartonx-pc` · T-0061 · _complete_ · commits: 837f62d
  UMissileLockComponent per cannon (rig LeftMissileLock/RightMissileLock): 4 degree aim cone, 60 m, line of sight blocked by world only; lock after 0.5 s, holds through <0.3 s wobble, breaks after 0.3 s off target, clears when the target dies. GetLockedTarget, GetLockProgress (reticle), OnLockChanged.
  Verified: 93/93 automation tests incl. new ETM.Weapons.MissileLock.Rules and .Component (cone, range, wall, kill)
  Remaining: Nothing visible in the headset until the missile (T-0062) and the reticle (T-0063)
- **2026-12-26 16:22Z** · `claude-code-dartonx-pc` · T-0061 · _claim_
  Claimed T-0061: Missile lock-on: hold a cannon's aim on an enemy 0.5 s to lock, break after 0.3 s off target
- **2026-12-26 16:21Z** · `owner` · T-0027 · _review_
  Approved. Owner in chat on 2026-12-26 after playing it on Quest 3: 'the stage looks nice, so we can move to the next level'. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 16:21Z** · `claude-code-dartonx-pc` · T-0027 · _complete_ · commits: 21d90de
  Level 2 greybox L2_Junction from Tools/LevelGen/make_l2_greybox.py: railway service trench left with the evacuation train beyond a safety barrier, relay shaft with the Conductor silhouette centre, power junction in the lower foreground (P-22), damaged transformer balcony and drone gantry right. Campaign plays it as Level 2 with stand-in waves; cooked.
  Verified: 91/91 automation tests incl. new ETM.Level2.GreyboxLayout (train beyond and above barrier, every carriage visible, Conductor in view); APK installed on Quest 3; owner played stage 2 on 2026-12-26
  Remaining: Train is static (movement and carriage counter with the Level 2 schedule, T-0029)
- **2026-12-26 16:05Z** · `claude-code-dartonx-pc` · T-0027 · _claim_
  Claimed T-0027: Level 2 arena greybox
- **2026-12-26 16:03Z** · `owner` · T-0059 · _review_
  Approved. Owner tested on Quest 3 and approved in chat on 2026-12-26 (Approve, do Level 2). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 16:03Z** · `owner` · T-0047 · _review_
  Approved. Owner tested on Quest 3 and approved in chat on 2026-12-26 (Approve, do Level 2). Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-12-26 16:03Z** · `claude-code-dartonx-pc` · T-0059 · _complete_ · commits: baa74c1
  Pause panel: menu button shows a world-space panel in front of the head naming the reason (menu, controller lost, headset off, system) with the resume countdown. Buttons drive it while the world is paused: trigger resumes, A/X recenters, B/Y Forward re-anchors. Nothing reaches the rig while paused; held buttons do not fire on resume.
  Verified: 90/90 automation tests (new ETM.Input.Router.PausePanelButtons, ETM.Platform.Interruptions.PausePanel); packaged APK installed on Quest 3; owner confirmed Resume, Recenter and Forward work in the headset 2026-12-26
  Remaining: None
- **2026-12-26 15:53Z** · `claude-code-dartonx-pc` · T-0059 · _claim_
  Claimed T-0059: Pause screen: panel with Resume, Recenter and Forward re-anchor, reason and resume countdown
- **2026-12-26 15:48Z** · `claude-code-dartonx-pc` · T-0047 · _complete_ · commits: e95b786
  Quest 3 device check: Meta_Quest_3 profile selected, 72 Hz held, Touch Plus controls all respond (owner retest). Recenter via system recenter only; in-game Recenter/Forward need a pause screen.
  Verified: VrApi logcat FPS samples, device ETM.log, owner control retest on Quest 3 2026-12-26
  Remaining: Pause screen with Recenter/Forward buttons; Quest 2 install under T-0057
- **2026-11-18 22:34Z** · `claude-code-dartonx-pc` · T-0047 · _claim_
  Claimed T-0047: Verify on a physical Quest 3 or 3S: install, tracking, Touch Plus input, 72 Hz, short combat test (P-31)
- **2026-11-18 22:19Z** · `owner` · T-0058 · _review_
  Approved. Owner played the build on Quest 3 and approved in chat. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-11-18 22:19Z** · `owner` · T-0020 · _review_
  Approved. Owner played the build on Quest 3 and approved in chat. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-11-18 21:05Z** · `claude-code-dartonx-pc` · T-0058 · _complete_ · commits: 0815b53
  Enemies die in a small explosion (flash plus debris, sized to the enemy, self-removing; bosses opt out). Needle Drones drift around their hover point (sideways, up/down, a little in/out as the rig sees them), each with its own pattern, slower during the warning. Branch stacked on t-0020.
  Verified: All 88 ETM tests pass (new: drone drift sweep/zone/never-still, burst spawn/flash/cleanup/pool reuse); APK installed on the Quest 3. Owner headset check pending.
  Remaining: Owner headset check
- **2026-11-18 20:53Z** · `claude-code-dartonx-pc` · T-0058 · _claim_
  Owner's third headset feedback
- **2026-11-18 20:47Z** · `claude-code-dartonx-pc` · T-0020 · _complete_ · commits: f5ba31c,3dfccc4,5d8f211
  Level 1 greybox generated by Tools/LevelGen/make_l1_greybox.py, played through the campaign flow (arena mode, stand-in waves until T-0026); lighting from behind the rig, unlit menu text; ground enemies now follow the ground and climb over low cover (owner saw them pass through the pipes).
  Verified: All 86 ETM tests pass incl. layout rules, arena mode and a Shardling climbing over a pipe; packaged and installed on the Quest 3. Owner headset re-check pending.
  Remaining: Owner headset re-check; T-0026 Level 1 schedule
- **2026-11-18 20:42Z** · `claude-code-dartonx-pc` · T-0020 · _claim_
  Owner headset test: enemies pass through the floor bars
- **2026-11-18 20:07Z** · `claude-code-dartonx-pc` · T-0020 · _complete_ · commits: f5ba31c,3dfccc4
  Level 1 greybox (bible section 9, P-22) generated by Tools/LevelGen/make_l1_greybox.py into /Game/ETM/Maps/L1_Breach; arena mode in the game mode plays any map with an objective and a director; the campaign flow loads L1_Breach for Level 1 (stand-in waves until T-0026). Lighting from behind the rig, unlit menu text.
  Verified: All 85 ETM tests pass incl. map layout rules (entrances in front, inside the aiming envelope, lanes 25+ deg apart, clear sight lines) and arena mode; PC render of the arena; packaged with L1_Breach in the manifest and installed on the Quest 3. Owner headset check pending.
  Remaining: Owner headset check of the arena; T-0026 Level 1 schedule
- **2026-11-18 19:43Z** · `claude-code-dartonx-pc` · T-0020 · _claim_
  Owner chose to split T-0006 and move on to the Level 1 greybox
- **2026-11-18 19:41Z** · `owner` · T-0006 · _review_
  Approved. Owner chose in chat to close T-0006 on the Quest 3 evidence and split the Quest 2 check into its own task. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-11-18 19:41Z** · `claude-code-dartonx-pc` · T-0006 · _complete_ · commits: bc6ed2d,890a0ba
  Packaged Android build (NDK API 32, JDK 21) deployed to a physical Quest 3: installs and launches, 72/72 FPS, no stale frames, CPU+GPU 11.8 ms, tracking and input good per the owner. Quest 2 check moved to its own task at the owner's request.
  Verified: Device install and runs on Quest 3 across four owner sessions (OVR metrics and device logs); full campaign loop played
  Remaining: Quest 2 deploy check (new task)
- **2026-11-18 18:55Z** · `owner` · T-0056 · _review_
  Approved. Owner checked the changes on the Quest 3 and approved in chat. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-11-18 18:53Z** · `claude-code-dartonx-pc` · T-0056 · _complete_ · commits: 9be1ed2
  Faster stand-in spawns (gaps 1.5-2.5 s, shorter slots), drones from left and right, muzzle flash 40 cm past the muzzle at half size, dimmer and at most every 0.25 s, cannon mounts 65 cm to each side. Branch stacked on t-0031.
  Verified: All 83 ETM tests pass (new: rapid-fire flash rate/position, stand-in spawn gaps and drone lanes); APK installed on the Quest 3. Owner headset check pending.
  Remaining: Owner headset check
- **2026-11-18 18:48Z** · `claude-code-dartonx-pc` · T-0056 · _claim_
  Owner asked to fix all three
- **2026-11-18 18:44Z** · `owner` · T-0031 · _review_
  Approved. Owner played the full loop on the Quest 3 and approved in chat. Recorded on the owner's behalf by claude-code-dartonx-pc.
- **2026-11-18 18:39Z** · `claude-code-dartonx-pc` · T-0031 · _complete_ · commits: 9e22f91,909c365,a14c5ab,18f33a7
  Campaign flow (9e22f91) plus three fixes from the owner's headset tests: panel text lit (909c365), rig placed on the range instead of the Entry map's player start so panels are reachable (a14c5ab), rig on a 1 m mount with a lower objective bulk so all lanes are visible (18f33a7).
  Verified: All 83 ETM tests pass (incl. cannon reach to every button and a clear centre-lane sightline); owner on Quest 3: START button works, all lanes visible.
  Remaining: Owner run through the whole loop (results, relocation fade, Level 2, ending, campaign results); visible pause indicator; failure screen

_91 older entries in `tracking/reports/`._
