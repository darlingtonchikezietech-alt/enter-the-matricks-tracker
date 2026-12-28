# Guided missile playtest on Quest 3 (T-0065, P-35)

| | |
|---|---|
| Headset | Meta Quest 3, Touch Plus controllers |
| Player | The owner (one person; this is not a tester panel) |
| Sessions | 26 and 27 December 2026, several builds |
| Last build | APK md5 `fd2e9cd3`, installed 27 December 10:09; its source is identical to game `main` at `7e8210c` |

## Result

The owner played both levels with missiles and completed both on 27 December. Every change asked for along the way is built and was played again.

| Check | Result | Evidence |
|---|---|---|
| Both levels played with missiles | Pass | Device log of 27 December: both levels completed (Level 1 after one failure). |
| Homing speed | Pass after changes | Owner asked for faster missiles, but slower than the bullets. After the change: "the missile speed is okay right now". |
| Effects and splash look | Pass | "the effect is quite good too" |
| Pod size and reload | Pass after changes | Owner asked for 5 per pod, all back at once, in 3 to 4 seconds instead of 7 (T-0073, T-0076). |
| Lock-on | Pass after changes | Owner asked for different lock colours for the left and right pod. Built and approved. |
| Launch sound | Pass after changes | Owner supplied the sound; tuned in T-0078. After that build: "on the test everything went well". |

## Open point: the boss

`tools/balance_sim.py` says the strongest possible missile play can destroy the Gatebreaker core in one opening; the design wants 2 to 3. In the owner's winning attempt on 27 December the log shows the core opening at least 3 times. That is one fight by one player, so it does not settle the question. Nothing was changed. Fallbacks if other players find the boss too easy: direct hit 160 instead of 300, or boss cores at 1.3 times their health.

## Not covered

- Other players.
- Quest 2.
