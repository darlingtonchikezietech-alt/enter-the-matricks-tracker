# M2 gate evidence (T-0025)

**State on 28 December 2026: not passed yet.** Performance is met on Quest 3. Weapon feel has been approved by the owner, but not tested with other players.

| Gate condition | State | Evidence |
|---|---|---|
| Sustained 72 Hz in representative combat | **Met on Quest 3, headset on a desk** | 30-minute run below |
| Weapon feel validated with testers | **Open** | Owner approval only; no tester has played |

## Performance: 30-minute run, 27 December 2026

Quest 3, APK md5 `fd2e9cd3` (its source is identical to game `main` at `7e8210c`). The game played itself through both levels, boss included, 40 levels in all.

| Check | Measured | Limit |
|---|---|---|
| CPU p95 | 5.36 ms | 11 ms |
| GPU p95 | 6.63 ms | 11 ms |
| Refresh rate | 72 Hz | 72 Hz |
| Missed frames | 0.68% | 1% |
| Peak memory | 699 MB | 1,843 MB |
| Memory growth | 3.2 MB | 60 MB |
| Thermal throttling | none | none |
| Crashes | 0 | 0 |

How representative it is: the waves allow up to 7 enemies at once, the same as the busiest phase of the full Level 1 (bible section 9). Shardlings, Needle Drones, Siphons and the Gatebreaker were present; Bulwarks and Lance Walkers were not.

Limits of this run:

- The headset was not worn. Head movement can add work.
- This build does not count draw calls (target 120 or fewer).
- Quest 2, the performance floor, has not been measured.

## Weapon feel: what is still needed

The release criteria (bible section 17) ask for at least 8 of 10 target players to call the shots heavy and powerful. The M2 gate says "testers" without a number. For each tester, record:

1. Did the shots feel heavy and powerful? (yes / no)
2. Did they learn to fire, vent and brace without help? (yes / no for each)
3. Any discomfort?
4. How many times did the boss's core open before it died?
