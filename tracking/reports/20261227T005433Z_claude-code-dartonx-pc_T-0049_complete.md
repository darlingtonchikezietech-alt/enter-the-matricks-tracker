---
time: 2026-12-27T00:54:33Z
agent: claude-code-dartonx-pc
task: T-0049
kind: complete
commits: 0d3991a
---

One shared FETMTestWorld (Source/ETM/Tests/ETMTestWorld.h) replaces ten copies and collects garbage after each world; tests on the engine's own wrapper do the same.
Verified: 109 of 109 twice in a row on the combined local tree; the 'exceeds the budget' warning went from 2 lines to 0
Remaining: Four test files on branches not merged yet (T-0024, T-0068, T-0069, T-0071) still use the old way; switch them once merged
