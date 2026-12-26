# Quest 3 device check (T-0047, P-31)

| | |
|---|---|
| Headset | Meta Quest 3 (`ro.product.model` = `Quest 3`), Developer Mode, adb serial ending ...W0 |
| Controllers | Touch Plus |
| Runtime | Meta OpenXR runtime 210.135.0 |
| Build | Android ASTC, Development, package `com.etm.prototype`, built from game commit `0815b53` (T-0058 branch, on top of T-0020) |
| Dates | First pass 2026-11-18, controls retest 2026-12-26 |
| Tested by | Owner on the headset; logs read by claude-code-dartonx-pc |

## Results

| Acceptance check | Result | Evidence |
|---|---|---|
| Same APK as the Quest 2 build installs and runs at 72 Hz | **Pass on Quest 3.** Same single Android APK (one package, one cook flavour, no Quest 3-specific build). Quest 2 install is still open under T-0057. | `adb install` succeeded. VrApi logcat during play: 243 one-second samples on 2026-11-18, 239 of them at `FPS=72/72` or `73/72`. The other 4 were 2 at 65/72, 1 at 88/72 and 1 at 79/90, around map loads and focus changes. The 2026-12-26 retest showed the same 72/73 Hz. The `90/90` lines came from the system shell while the game was not in focus. |
| Both Touch Plus controllers drive the cannons: triggers, grips (P-12 gate), A/B/X/Y, stick clicks, menu | **Pass.** The owner reported every control working in the 2026-12-26 retest. See the notes below for what each button is meant to do today. | Owner report in chat. The runtime lists `XR_META_touch_controller_plus`. Device log has a GripVent vent recorded by the P-12 gate (`VentStats scheme=GripVent ... vents=1`). Full campaign runs on the headset (L1 0:37 at 92%, L2 0:35 at 60%) need both triggers. |
| Recenter and Forward re-anchor work | **Partial.** The system recenter (hold the Meta button) re-anchors the rig through `VRHeadsetRecenter`. The game's own Recenter and Forward re-anchor (`UETMInterruptionSubsystem::RequestRecenter` / `RequestForwardReAnchor`) exist and are covered by automation tests, but there is no pause screen to trigger them on the headset yet. | Code and tests. Owner check of the system recenter. |
| Active device profile is Meta_Quest_3 or Meta_Quest_3S in the log | **Pass.** | `LogInit: Selected Device Profile: [Meta_Quest_3]`. The profile pushes `sg.ShadowQuality 3 -> 1` and the other Quest 2 baseline values pinned in T-0046. |

## Notes on buttons with no visible action yet

These buttons are read and routed correctly, but nothing on screen answers them yet. They count as working at the input level only:

- **Menu (left):** toggles the gameplay pause (log: `Paused: reason 2`). There is no pause screen, so the world just freezes.
- **Y / B:** fire `OnConfirmInteraction` (objective interaction, bible section 4), which nothing listens to yet.
- **Stick clicks:** brace only in the alternative A/B vent scheme. The default grip-vent scheme braces on A/X.

## Follow-ups

- Pause screen with Resume, Recenter and Forward re-anchor buttons. This closes the partial recenter check above on the headset.
- T-0057: the same APK on a physical Quest 2.
