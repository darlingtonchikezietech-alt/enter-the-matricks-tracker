# M3 gate evidence (T-0033)

**State on 31 December 2026: not passed yet.** Both missions play from the title to the ending in the packaged build. Pressing RETRY on the headset has not been seen in a log, and the M2 gate (T-0025) is still open.

| Gate condition | On PC | In the packaged build, on Quest 3 |
|---|---|---|
| Campaign completable | **Met** | **Met** on 29 December 2026 (T-0029 build), Level 1 in 2:33 and Level 2 in 2:15 |
| Bosses | **Met** | **Met**, both dates |
| Checkpoints survive closing the game | **Met** (T-0083) | **Met** on 31 December 2026: CONTINUE went back to the Conductor, and the level was finished from there |
| Failure and retry | **Met** (T-0083) | Partly: Level 2 was lost on 31 December 2026 at the first checkpoint. The log ends without a retry |
| Ending | **Met** | **Met** on 31 December 2026: the ending, then the campaign results, then the title |

The session of 31 December was played by the owner on Standard, with the package below. The owner's verdict: "Everything works". The log shows no error, and 72 Hz. Level 1 took 2:35 at 88% accuracy.

## PC checks, 29 December 2026

Run in the editor's game mode, without a headset or graphics. The source is branch `t-0083` (`db39d2a`).

- **Automated tests:** 140 of 140 passed.
- **All difficulties:** the autopilot finished both levels on Assisted, Standard and Veteran without a failure.
- **Continue:** the game was killed twice while playing. The next start continued from the start of Level 2, then from the Level 1 boss.
- **Retry everywhere:** the autopilot lost once in each of the 13 phases of both levels (`ETM.Soak 1 Standard Lose`), and finished both.
- **Long run on Veteran, losing in every phase:** 86 minutes of play in 15 minutes, 28 levels finished, 189 failures and retries, no error. Memory moved between 2,684 and 2,726 MB with no upward trend.

These runs say nothing about headset performance, comfort or readability.

## Quest package

It builds: `ETM-arm64.apk`, md5 `e7332fd7376940c0b6153c4104bcc7c0`. Installed on the owner's Quest 3 on 29 December 2026.

## Still needed to pass

1. T-0025 (M2 gate): testers other than the owner, or the owner's decision to go ahead without them.
2. One RETRY after losing, on the headset.

## Worth knowing

The bible asks for a first Standard run of 18 to 24 minutes. The owner's run took about 5 minutes of play. The owner asked for the shorter waits (P-36), so this is no defect, but the target and the game now disagree.
