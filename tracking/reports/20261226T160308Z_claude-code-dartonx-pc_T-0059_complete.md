---
time: 2026-12-26T16:03:08Z
agent: claude-code-dartonx-pc
task: T-0059
kind: complete
commits: baa74c1
---

Pause panel: menu button shows a world-space panel in front of the head naming the reason (menu, controller lost, headset off, system) with the resume countdown. Buttons drive it while the world is paused: trigger resumes, A/X recenters, B/Y Forward re-anchors. Nothing reaches the rig while paused; held buttons do not fire on resume.
Verified: 90/90 automation tests (new ETM.Input.Router.PausePanelButtons, ETM.Platform.Interruptions.PausePanel); packaged APK installed on Quest 3; owner confirmed Resume, Recenter and Forward work in the headset 2026-12-26
Remaining: None
