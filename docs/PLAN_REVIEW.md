# Plan Review: Product Bible v1.0 → v1.1

**Reviewed:** 2026-11-16 · **Reviewer:** Claude (AI) · **Result:** 22 patches applied to `docs/PRODUCT_BIBLE.md`, each tagged `[P-xx]` in the text.

How the review was done:
- Read the bible end to end and checked every cross-reference (timeline ↔ checkpoints ↔ health ↔ enemy values ↔ boss specs ↔ budgets).
- Recomputed every number with `tools/balance_sim.py`. It runs in CI with `--check`, so a future tuning change that breaks a design rule fails the build.
- Checked current platform facts. Meta has announced that Quest 2's final OS is v2.13 and that new Quest 2 app submissions close in December 2027.
- Compared the three concept images with the bible (see `CONCEPT_ART_REVIEW.md`).

Severity: **Blocker** = the plan contradicts itself or can't ship as written · **Major** = a designer or engineer would have to guess · **Minor** = clarity.

| ID | Sev | Area | Problem found (the "loop") | Patch applied |
|---|---|---|---|---|
| P-01 | Blocker | Heat (§5) | Venting was allowed during an overheat lock. The sim showed that "hold the trigger until it locks, then vent" makes 98 dps per cannon and beats skilled burst play (91 dps). That breaks the heat-discipline pillar. Vent vs passive stacking was also undefined. | Venting is disabled while locked. Vent replaces passive cooling (they don't stack). The shot that crosses 100 still fires. Burst play now wins: 91 vs 60 dps. |
| P-02 | Major | Damage (§5, §7, bosses) | It wasn't clear whether boss nodes and cores get the ×2 weak-point bonus. Boss time-to-kill swings by 2× depending on the reading. Bulwark's shield was only described as "highly resistant". | Defined the list of designated weak points (all ×2), raw-HP convention, Bulwark shield ×0.1. |
| P-03 | Major | Level 1 (§9) | The text said 60 non-boss enemies. The storyboard rows add up to **51**. | Changed to 51. CI checks it. |
| P-04 | Blocker | Checkpoints (§6) | "Boss checkpoints restore a preset" but the checkpoint list had no boss checkpoints. Dying to the Gatebreaker would replay 2+ minutes. | Added boss-start checkpoints (L1 07:15, L2 05:00) and defined the preset values. |
| P-05 | Major | Health (§6) | Repair was defined only for Level 1's midpoint, while Level 2 also has one. | +60 rig at both midpoints. The objective is never repaired mid-level. |
| P-06 | Blocker | Conductor | "Recurring attack interrupts reopen the core" had no mechanic behind it. At 50% accuracy the core needs about 4 windows, but only 3 node sets exist, so the boss could softlock. | Added a sweep emitter (160 HP) exposed at every sweep warning. Breaking it opens the core for 5 s. Sweeps repeat about every 10 s. |
| P-07 | Major | Conductor | Pairing failure state was undefined. | Both nodes reset to full and reopen after 3 s. |
| P-08 | Major | Conductor / brace | The storyboard said the Conductor "redirects attacks toward the junction", but players are told to brace against the sweep, and brace doesn't protect the objective. | The sweep targets the rig (braceable). Junction pressure comes from adds. |
| P-09 | Major | Enemies (§7) | Missing values: Bulwark has no attack, Lance chamber and bomber pod have no HP, Gatebreaker and Conductor attacks have no damage, Shardling's rig behaviour is unclear. | Filled in every value; see §7 "Initial damage values". |
| P-10 | Major | Gatebreaker | "Core opens after each *failed* attack cycle" was ambiguous (interrupted? completed?). The trigger for phase 3 was undefined. | The core opens after every furnace attack: 6 s if interrupted, 4 s if not. Phase 3 starts at ≤30% core. |
| P-11 | Major | Controls | Snap-rotating the rig swings the ±65° aiming envelope away from fixed lanes, so a player could rotate threats out of reach. | No snap rotation in combat. Forward re-anchor moved to the pause menu. |
| P-12 | Major | Controls | Grip-to-vent: players squeeze grip naturally while "holding" handles, which causes accidental vents that block firing. | 0.85 analog threshold + 100 ms hold. M1 A/B-tests an alternative mapping. |
| P-13 | Minor | Timing (§8) | "Narrative minimum" was undefined. | 60% of the phase slot + required dialogue finished. |
| P-14 | Blocker | Narrative timing | Train/power progress could visibly finish while the boss is still alive, or the train could leave a slow player behind. | Progress is capped at 90% until the final core dies. The last 10% plays in the resolution beat. |
| P-15 | Blocker | Platform | **New fact:** Meta has made Horizon OS v2.13 Quest 2's final feature release and accepts new Quest 2 apps only through **December 2027**. | Hard deadline added: target submission Q3 2027, no dependence on post-v2.13 features. |
| P-16 | Blocker | IP / title | "Enter The Matricks" is phonetically near-identical to *Enter the Matrix* (2003), an existing game in the very franchise §2 says to avoid. Concept art CA-03 also uses "Defend Zion" and "Sentinel". The repos are public. | Risk raised to High. ETM is an internal codename only. No public branding until clearance. Franchise terms banned from all assets and prompts. *Not legal advice.* |
| P-17 | Major | Concept art | The images contradict the bible on canopy, ammo, weapon type, enemies, HUD, and camera. | `CONCEPT_ART_REVIEW.md` governs. The images are mood reference only. |
| P-18 | Minor | Weapons | No max range or damage falloff defined. | 60 m trace, no falloff. |
| P-19 | Minor | Health | "Repair fixed between selected encounter phases" was vague. | Merged into P-05 with exact times. |
| P-22 | Minor | Level 1 arena | "Transfer equipment sits beyond the player's rig" could read as *behind*, which conflicts with "never look behind". | In front and below, centre lane. |
| P-24 | Major | Schedule | The 16-week plan had no calendar anchor, so it couldn't be checked against the P-15 deadline. | Weeks are anchored to the team start date in `DEVELOPMENT_PLAN.md`, with ≥12 weeks of slack before the cutoff. |
| P-30 | Minor | Scoring | "Damage prevented" was undefined. | Brace-absorbed damage + damage from interrupted attacks. |
| P-31 | Major | Platforms | **Owner decision, 2026-11-17:** make the game available on Quest 3 too. v1.1 listed Quest 3/3S as later platform work. | Quest 2, 3 and 3S ship in the first release from one build. Quest 2 stays the performance floor; Quest 3/3S use the same settings until measured. Quest 3/3S device checks added to the hardware gates and release criteria. See `docs/decisions/ADR-0003-quest-3-support.md`. |
| P-32 | Minor | Gatebreaker (§9) | **Accepted by the owner 2026-11-17 (found in T-0021).** Phase 3 says "one telegraphed artillery attack (35 rig damage) must still be respected" but not how often it comes, how long its warning is, or whether it can be interrupted. | Implemented as: in phase 3 the boss alternates artillery and furnace attacks; artillery has a 2 s warning (barrel rises), cannot be interrupted, can be braced, and does not open the core. |
| P-34 | Major | Weapons (§5), bosses (§9, §10) | **Owner decision, 2026-11-18, after the first headset test:** the cannons fired too slowly and overheated too soon ("let it have 100 before reload, and it should shoot fast"). | Fire rate 4 → 10 shots/s, damage 40 → 25 (the owner chose the middle option), heat per shot 9 → 1, so a cold cannon overheats after 100 shots in 9.9 s. Sustained both-cannon output rises from ≈181 to ≈408 dps, so boss cores were retuned to keep 2–3 exposures: Gatebreaker 3,000 → 6,500 HP (phase 3 at 1,950), Conductor 3,600 → 8,000 HP. Common enemies keep their HP and die moderately faster (Shardling 0.4 s, Bulwark body 2.0 s with one cannon). Burst + vent still beats holding the trigger (204 vs 169 dps per cannon), but only just. |
| P-33 | Minor | Timing (§8) vs bosses | **Accepted by the owner 2026-11-17 (found in T-0021).** P-13 (a finished phase waits for 60% of its slot) also applies to boss phases, so a fast Gatebreaker kill waits until 81 s of its 135 s slot before the resolution beat starts. | Kept: the 60% rule applies to boss phases too. A fast kill holds the resolution beat until 60% of the boss slot; the boss collapse and narrative fill that time. |
| P-35 | Major | Weapons (§5), input (§4), bosses (§9, §10) | **Owner decision, 2026-12-26, after the Level 2 headset test:** add a secondary weapon, "a missile launcher shooting a secondary bullet that can explode on impact, probably a guided missile", and a reload that does not wait for the weapon to run dry. | Each cannon arm carries a 2-missile pod. Hold aim on an enemy for 0.5 s to lock; a locked missile homes, an unlocked one flies straight. Explodes on impact: 300 direct, 120 splash within 3 m with linear falloff; never damages the rig or the objective; weak-point ×2 on direct hits only; armour rules and boss immunity still apply. Pods reload by themselves, one missile every 7 s, separate from heat; firing with one missile left is allowed. B fires the right pod, Y the left (owner chose B/Y; contextual confirm shares the button only while a prompt is shown). Missile speed 25 m/s with a bright trail; no camera motion. Cannon reload question answered by the existing heat model: grips vent at any time, passive cooling is automatic. Numbers are provisional until `tools/balance_sim.py` confirms boss cores still take 2–3 exposures. **Superseded in part on 2026-12-26 by owner headset tuning:** 5 missiles per pod, 50 m/s, whole pod back in 4 s, or 5 s from empty. |

(P-20, P-21, P-23 and P-25–P-29 were checked and need no change: overheat timing ≈3 s ✔, both-cannon peak 320 dps ✔, Needle Drone killable in its 1.5 s telegraph ✔, active caps match the performance budget ✔, Level 2 population 39 ✔, the 72 Hz frame maths ✔.)

## Key numbers after the patches (from `tools/balance_sim.py`)

- *(Superseded by P-34.)* A cold cannon overheats after **9.9 s / 100 shots**. Overheat recovery takes **4.0 s** (passive only).
- Sustained output per cannon (P-34): trigger held **169 dps**, burst + vent **204 dps**. Both cannons ≈ **408 dps** against a 500 dps theoretical peak. Encounter designers should plan around about 180, not 320.
- Cannons only: Gatebreaker core **~2.3 exposures** at 70% accuracy. Conductor core **~2.3** at 70% and **~3.2** at 50% (so the P-06 fallback is needed).
- With missiles (P-35 as retuned by the owner in T-0073 and T-0076: 5 per pod, back in 4 to 5 s): strongest play at 70% accuracy kills the Gatebreaker core in **1** exposure and the Conductor core in 2, and missiles sustain about 500 dps against 408 for the cannons. Direct damage of 160, or 1.3 times the core health, restores 2–3 exposures. Owner decision pending (T-0060, T-0065).

## Open questions for the owner (not decided by this review)

1. Final title and naming-clearance budget (P-16).
2. Team start date. Without it, M0–M5 can't be put on a calendar (P-24).
3. Should PCVR or Quest 3 become the *lead* platform if the Quest 2 deadline slips? This would be a scope decision, logged as an ADR.
