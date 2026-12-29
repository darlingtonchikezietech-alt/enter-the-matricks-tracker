# M3 gate evidence (T-0033)

**State on 29 December 2026: not passed yet.** Both missions play from the title to the ending. The newest parts (settings, continue, failure panel) have been checked on a PC only, and the gate asks for a packaged build.

| Gate condition | On PC | In the packaged build, on Quest 3 |
|---|---|---|
| Campaign completable | **Met** | **Met** by the owner on 29 December 2026 with the T-0029 build: Level 1 in 2:33, Level 2 in 2:15, 91% accuracy in both |
| Bosses | **Met** | **Met** in the same run |
| Checkpoints survive closing the game | **Met** (T-0083) | Open |
| Failure and retry | **Met** (T-0083) | Open: the owner's run had no failure, and the failure panel is new |
| Ending | **Met** | Open: the owner's run was not checked for it separately |

## PC checks, 29 December 2026

Run in the editor's game mode, without a headset or graphics. The source is branch `t-0083` (`db39d2a`).

- **Automated tests:** 140 of 140 passed.
- **All difficulties:** the autopilot finished both levels on Assisted, Standard and Veteran without a failure.
- **Continue:** the game was killed twice while playing. The next start continued from the start of Level 2, then from the Level 1 boss.
- **Retry everywhere:** the autopilot lost once in each of the 13 phases of both levels (`ETM.Soak 1 Standard Lose`), and finished both.
- **Long run on Veteran, losing in every phase:** 86 minutes of play in 15 minutes, 28 levels finished, 189 failures and retries, no error. Memory moved between 2,684 and 2,726 MB with no upward trend.

These runs say nothing about headset performance, comfort or readability.

## Quest package

It builds: `ETM-arm64.apk`, md5 `e7332fd7376940c0b6153c4104bcc7c0`. It is not installed yet.

## Still needed to pass

1. T-0025 (M2 gate): testers other than the owner, or the owner's decision to go ahead without them.
2. T-0029 approved, with proposal P-38.
3. One headset session with the package above:
   - finish both levels and watch the ending;
   - lose once, read the panel, and press RETRY;
   - close the game in the middle of a level, open it again, and press CONTINUE.

## Worth knowing

The bible asks for a first Standard run of 18 to 24 minutes. The owner's run took about 5 minutes of play. The owner asked for the shorter waits (P-36), so this is no defect, but the target and the game now disagree.
