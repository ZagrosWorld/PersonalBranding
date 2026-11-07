---
title: "I Run a Fleet of AI Agents Across Three Machines. Here's What Broke."
speaker: ["Kyle Jaejun Lee"]
company: "KRAFTON (per metadata)"
date: 2026-07-08
url: https://www.youtube.com/watch?v=4kYl2_mqmnQ
batch: "Agentic Engineering Practice"
format: "recorded talk (~9 min, screen recordings, no Q&A)"
tags: [agent-fleet, hierarchy, file-state, context-reset, review-gate, multi-machine, kubernetes]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# I Run a Fleet of AI Agents Across Three Machines — Kyle Jaejun Lee

He introduces himself as "Kyle" ([0:00](https://youtu.be/4kYl2_mqmnQ?t=0)). His surname and the KRAFTON affiliation come from metadata; KRAFTON isn't mentioned in the captions.
- **Coverage:** all 252 available caption segments read (0:00–9:07). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Setup:** "three machines" ([0:02](https://youtu.be/4kYl2_mqmnQ?t=2)). A MacBook (sleeps), Linux A for long-running coding, Linux B for side projects, one control plane. "a normal Tuesday" ([0:43](https://youtu.be/4kYl2_mqmnQ?t=43)).
- **The human broke first:** he became "the scheduler" ([1:07](https://youtu.be/4kYl2_mqmnQ?t=67)), the memory and the reviewer for six contexts.
- **Insight:** how "executives" run thousands ([1:31](https://youtu.be/4kYl2_mqmnQ?t=91)), by separating context. So he built a hierarchy, "CEO, VP, manager, worker" ([1:47](https://youtu.be/4kYl2_mqmnQ?t=107)).
  - These are real entity types, "not a cute metaphor" ([1:52](https://youtu.be/4kYl2_mqmnQ?t=112)), each with scoped context and an approval boundary. Context flows down, results flow up.
- **State in files:** shared/, machines/, and per-workspace mission, status and a "handoff" folder ([2:34](https://youtu.be/4kYl2_mqmnQ?t=154)).
- **Practical tip:** don't "compact" ([2:48](https://youtu.be/4kYl2_mqmnQ?t=168)), because you can't choose what survives. "I reset" ([2:58](https://youtu.be/4kYl2_mqmnQ?t=178)): clear the context, then re-read the handoff and history files. This survives crashes.
- **Alignment:** a "review gateway" ([3:28](https://youtu.be/4kYl2_mqmnQ?t=208)). Each plan submission blocks until he approves, then "a hook fires" the work ([3:37](https://youtu.be/4kYl2_mqmnQ?t=217)). A single web inbox. Built by an "infra team" of agents ([3:53](https://youtu.be/4kYl2_mqmnQ?t=233)).
- **"Five things broke"** ([4:08](https://youtu.be/4kYl2_mqmnQ?t=248)):
  1. The orchestrator did work itself instead of dispatching. Fix: a "CLI harness" ([4:22](https://youtu.be/4kYl2_mqmnQ?t=262)) with skills so dispatch is the only path.
  2. Too many worker panes; even tmux "capture pane" ([4:44](https://youtu.be/4kYl2_mqmnQ?t=284)) failed.
  3. "out of memory" ([4:55](https://youtu.be/4kYl2_mqmnQ?t=295)) from Claude Code and MCP processes.
  4. "credentials" ([5:09](https://youtu.be/4kYl2_mqmnQ?t=309)) crossed between workspaces. Fix: fully separated environments.
  5. The laptop died mid-job. Fix: "a boot command" ([5:52](https://youtu.be/4kYl2_mqmnQ?t=352)) restores the fleet from file state.
- **Multi-machine:**
  - Context moves via "Git" ([6:31](https://youtu.be/4kYl2_mqmnQ?t=391)) and tmux "send-keys" over SSH ([6:35](https://youtu.be/4kYl2_mqmnQ?t=395)).
  - Conflicts are avoided with per-machine directories; shared state changes only through PRs ("boring").
  - Review requests go "over SSH into one" main gateway ([7:14](https://youtu.be/4kYl2_mqmnQ?t=434)) on an always-on box.
  - "Discord" ([7:42](https://youtu.be/4kYl2_mqmnQ?t=462)) as router, one bot per machine; the "phone" ([7:47](https://youtu.be/4kYl2_mqmnQ?t=467)) is the remote.
- **Unsolved:** cross-machine consistency, Mac-only tools (MCP, browser), secure credential handoff, resource placement. These are questions "Kubernetes" already answers ([8:31](https://youtu.be/4kYl2_mqmnQ?t=511)), so the plan is an orchestration layer on top of Kubernetes.

## Architecture
```mermaid
flowchart TD
  ME[Human approver phone] --> DC[Discord router bot per machine]
  DC --> GW[Main review gateway always on]
  GW --> CEO[CEO agent]
  CEO --> VP[VP agents]
  VP --> MG[Manager agents]
  MG --> WK[Worker agents via CLI dispatch]
  WK --> FS[Workspace files mission status handoff]
  FS --> GIT[Git sync across machines]
```

## Evidence
- Personal practice with no metrics. Live screen footage is described but not verifiable from the captions.

## Lessons
- Externalize state to files so reset beats compaction. Block every plan at one review gate. Make delegation the only path.

## Quotes
- "I don't compact, I reset." ([2:58](https://youtu.be/4kYl2_mqmnQ?t=178))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** a solo-scale factory where hierarchy, file state and a blocking gate mirror enterprise patterns. Heading toward Kubernetes is the natural convergence.

## Key concepts (prospective pages)
[[Agent hierarchy]] · [[Context reset]] · [[File-based agent state]] · [[Review gateway]] · [[Multi-machine agents]]

## Open questions
- How does he catch drift between hierarchy layers beyond plan approval?

## References
- Talk: https://www.youtube.com/watch?v=4kYl2_mqmnQ
