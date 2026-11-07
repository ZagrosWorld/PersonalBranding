---
title: "The Self-Improving OSS Agent Stack"
speaker: ["Marc Klingen"]
company: Langfuse
date: 2026-10-06
url: https://www.youtube.com/watch?v=TeErpYBUIeM
batch: "Self-Improving Agents"
format: talk with demo (~17 min, no Q&A captured)
tags: [self-improving-agents, langfuse, evals, datasets, human-in-the-loop, tracing, open-source, changelog-agent, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# The Self-Improving OSS Agent Stack — Marc Klingen (Langfuse)

**Identity:** self-stated: "Mark, one of the founders of Langfuse" ([0:19](https://youtu.be/TeErpYBUIeM?t=19)). The spelling is from the metadata.

**Caption problems:**
- length fuse / language / langu all mean Langfuse.
- "evil" means eval.
- change lock / chain lock rider means changelog writer.
- "crown job" ([15:25](https://youtu.be/TeErpYBUIeM?t=925)) means cron job.
- "codeex goal mode" ([8:53](https://youtu.be/TeErpYBUIeM?t=533)) is as captioned.
- "u Peter" ([1:00](https://youtu.be/TeErpYBUIeM?t=60)) likely means Peter Steinberger; this is unverified.

**Coverage:** all 487 available caption segments (0:01–16:47) were read. The only caption-free stretch of 10 s or more is 0:01–0:12. The captions end mid-thanks, so no Q&A is captured. The demo screens are on slides only.

## TL;DR
- **Trend:** "I don't write prompts, I have loops" ([1:00](https://youtu.be/TeErpYBUIeM?t=60)). Models improved from Langfuse's start "in 2023" ([3:48](https://youtu.be/TeErpYBUIeM?t=228)), when their GitHub issue-to-PR experiment could only edit single-file apps.
- **Reference loop:** online tracing and monitoring plus offline datasets, experiments and evals. You must bring "the online and the offline together" ([2:29](https://youtu.be/TeErpYBUIeM?t=149)). Otherwise you benchmark on stale data or monitor without benchmarking.
  - Doing this by hand is "a lot of manual labor" ([2:44](https://youtu.be/TeErpYBUIeM?t=164)).
  - Layered-loop view, as in "the loopcraft article" ([3:20](https://youtu.be/TeErpYBUIeM?t=200)): token loop → coding assist → agents reasoning about what to fix and verifying the fixes.
- **Where humans stay involved:**
  - aligning datasets and evaluators
  - reviewing proposed fixes, because of the risk of "overfitting" ([4:35](https://youtu.be/TeErpYBUIeM?t=275)) to a "random quirk" ([4:55](https://youtu.be/TeErpYBUIeM?t=295))
- **Where AI is used now:**
  - most often "proposing fixes" ([5:07](https://youtu.be/TeErpYBUIeM?t=307)) by hill-climbing on datasets while you "maintain the boundary" ([5:39](https://youtu.be/TeErpYBUIeM?t=339))
  - "over the last I'd say month" ([5:46](https://youtu.be/TeErpYBUIeM?t=346)), also maintaining datasets and proposing evaluators, e.g. "answer in the same language as the user" ([6:32](https://youtu.be/TeErpYBUIeM?t=392))
  - Handing this over entirely risks "more slop" ([6:57](https://youtu.be/TeErpYBUIeM?t=417)). Targets keep changing: you "assemble the plane while you're flying" it ([7:36](https://youtu.be/TeErpYBUIeM?t=456)).
- **2×2 quadrant:**
  - Manual is "very high time invest" ([8:34](https://youtu.be/TeErpYBUIeM?t=514)) with high quality.
  - Full automation ("codeex goal mode", [8:53](https://youtu.be/TeErpYBUIeM?t=533)) spends tokens without much sense.
  - The "promised land" ([9:02](https://youtu.be/TeErpYBUIeM?t=542)) is human direction plus automation of the tedious parts, with implicit signals feeding it, e.g. customers who "swear at the support agent" ([9:53](https://youtu.be/TeErpYBUIeM?t=593)).
- **Demo, a changelog writer agent** ([11:15](https://youtu.be/TeErpYBUIeM?t=675)):
  - It drafts docs and changelog PRs after merges. Bad comms could "sabotage our releases" ([11:29](https://youtu.be/TeErpYBUIeM?t=689)).
  - Human approvals and "change requests" ([11:50](https://youtu.be/TeErpYBUIeM?t=710)) feed observability. A coding agent with Langfuse skills found the writer factually correct but "clarity is" low ([12:46](https://youtu.be/TeErpYBUIeM?t=766)). The edit ratio is high ([12:52](https://youtu.be/TeErpYBUIeM?t=772)), and internal "jargon" leaks ([12:57](https://youtu.be/TeErpYBUIeM?t=777)).
  - The agent proposed dataset and evaluator changes ([13:27](https://youtu.be/TeErpYBUIeM?t=807)) and a new implementation. The "v2 candidate" ([14:22](https://youtu.be/TeErpYBUIeM?t=862)) kept format and accuracy scores and improved user-facing language.
  - It was merged "a bit yolo" ([14:40](https://youtu.be/TeErpYBUIeM?t=880)), acceptable because the agent only raises PRs. Released via prompt management.
- **Best users:** they run loops as a "crown job" ([15:25](https://youtu.be/TeErpYBUIeM?t=925)) over production signals and traces.
- **Implications:** Langfuse workloads are becoming "read" intensive ([16:13](https://youtu.be/TeErpYBUIeM?t=973)). "Own the data layer" ([16:21](https://youtu.be/TeErpYBUIeM?t=981)): retain long histories and do "not sample them" ([16:36](https://youtu.be/TeErpYBUIeM?t=996)).

## Architecture
```mermaid
flowchart LR
  PR[Merged PR] --> CW[Changelog writer agent]
  CW --> DOCPR[Docs and changelog PR]
  DOCPR --> HUM[Human approve or request changes]
  HUM --> OBS[Traces and feedback in Langfuse]
  OBS --> CA[Coding agent with Langfuse skills]
  CA --> DS[Update datasets and evaluators]
  CA --> V2[New implementation candidate]
  DS --> BT[Backtest v1 vs v2]
  V2 --> BT
  BT --> CW
```

## Evidence
- One internal demo. The deltas are described verbally, with no numbers in the captions.

## Lessons
- Humans set the boundary (datasets and evaluators); AI optimizes inside it.
- Retain unsampled traces long term.

## Quotes
- "maintain the boundary" ([5:39](https://youtu.be/TeErpYBUIeM?t=339))
- "assemble the plane while you're flying" ([7:36](https://youtu.be/TeErpYBUIeM?t=456))

## Q&A
None captured.

## Our analysis: layered context for Mahdi
- **Librarian lens:** the jargon-leak finding is a controlled-vocabulary problem: user language versus system language.
- **Reliable AI:** the PR-only blast radius justifies the "yolo" merge. Note that condition.

## Key concepts
[[Self-improving agents]] · [[Evals]] · [[Datasets]] · [[Human in the loop]] · [[Overfitting]] · [[Tracing]] · [[Langfuse]] · [[Implicit feedback]]

## Open questions
- How do you detect eval drift when agents propose their own evaluators?

## References
- Talk: https://www.youtube.com/watch?v=TeErpYBUIeM
