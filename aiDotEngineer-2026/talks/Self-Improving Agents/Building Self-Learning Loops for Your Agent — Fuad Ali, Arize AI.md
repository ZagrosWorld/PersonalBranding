---
title: "Building Self-Learning Loops for Your Agent"
speaker: ["Fuad Ali"]
company: Arize AI
date: 2026-10-11
url: https://www.youtube.com/watch?v=fnuNVFgLjHA
batch: "Self-Improving Agents"
format: hands-on workshop (~39 min, setup interrupted by Wi-Fi, brief floor exchanges)
tags: [self-learning-loops, arize, signal, agent-skills, harness-as-a-judge, agent-experiments, observability, workshop, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Building Self-Learning Loops for Your Agent — Fuad Ali (Arize AI)

**Identity:** self-stated: "My name's Fuad Ali. I work in product at Arise AI" ([0:12](https://youtu.be/fnuNVFgLjHA?t=12)). He previously worked on distributed systems at "SpaceX" ([0:57](https://youtu.be/fnuNVFgLjHA?t=57)). Aparna (co-founder and CPO), Lori/Laurie and "Dat" help in the room.

**Caption problems:**
- Arise / rise means Arize.
- Clockcode / Clock / cloud mean Claude Code.
- "semantic inventions" means semantic conventions.
- "M file" means .env.
- "Observe View platform" is likely a mis-caption, meaning unclear.

**Unverified claims:** these are vendor claims: "over 1 trillion" spans ([4:00](https://youtu.be/fnuNVFgLjHA?t=240)), "60 million" evals per month ([4:05](https://youtu.be/fnuNVFgLjHA?t=245)), customer names, and "first to the market with LLM as a judge back in 2023" ([1:36](https://youtu.be/fnuNVFgLjHA?t=96)).

**Coverage:** all 996 available caption segments (0:12–38:54) were read.
- There are no caption segments in several stretches between 14:34 and 21:29 (14:34–14:53, 16:20–16:42, 17:13–17:50, 18:24–19:24, 21:05–21:29) or at 38:34–38:54. They fall during attendee setup amid Wi-Fi trouble; the cause is unknown and the audio wasn't checked.
- One attendee remark is captioned: "The Git clone is not installing" ([16:17](https://youtu.be/fnuNVFgLjHA?t=977)). Replies to unheard questions appear around 15:28.
- The verify path was described, not demoed. The UI is on screen only.

## TL;DR
- **Framing:** a rocket consumes its own telemetry to course-correct, and agents should do the same.
  - Software 1.0: a human reads dashboards. 2.0: a human prompts. "phase three" ([2:48](https://youtu.be/fnuNVFgLjHA?t=168)): coding agents read the telemetry.
  - Observability must move to "programmatic interfaces" that agents consume ([3:45](https://youtu.be/fnuNVFgLjHA?t=225)). Ramp Labs is cited as a non-customer example ([4:36](https://youtu.be/fnuNVFgLjHA?t=276)).
- **Problem:** "the failures that cost you are invisible at launch" ([5:10](https://youtu.be/fnuNVFgLjHA?t=310)). They show up as a page "at 3:00 a.m." ([6:02](https://youtu.be/fnuNVFgLjHA?t=362)).
- **Demo app:** the "Wonder Toys" shopping assistant ([6:21](https://youtu.be/fnuNVFgLjHA?t=381)): OpenAI Agents SDK, FastAPI, vector search with a text fallback, traced to Arize. The planted bug is around "price gates" ([8:35](https://youtu.be/fnuNVFgLjHA?t=515)): "birthday gift under $30" returns items over $30.
- **Signal:** "one toggle" in project settings ([9:29](https://youtu.be/fnuNVFgLjHA?t=569)).
  - It reads every trace, cluster[s] failures by root cause ([9:42](https://youtu.be/fnuNVFgLjHA?t=582)) and dedupes them.
  - It connects to GitHub and Datadog, writes an investigation with severity and evidence, and opens a PR.
  - Demo of an existing setup ([21:41](https://youtu.be/fnuNVFgLjHA?t=1301)): Python "serialization" issues ([22:02](https://youtu.be/fnuNVFgLjHA?t=1322)) with a PR already opened, and a stock agent "fabricating results" ([22:27](https://youtu.be/fnuNVFgLjHA?t=1347)) with a hypothesis, evidence and a proposed fix. We've still left the code review to a human (as captioned) ([22:54](https://youtu.be/fnuNVFgLjHA?t=1374)), which they recommend.
  - It can trigger on alerts, e.g. an eval above a "1% trigger" rate ([25:29](https://youtu.be/fnuNVFgLjHA?t=1529)).
- **Arize skills** ([11:20](https://youtu.be/fnuNVFgLjHA?t=680)): for Cursor, Claude Code, Codex "or 40-plus other coding agents" ([11:26](https://youtu.be/fnuNVFgLjHA?t=686)). They read traces, build datasets from failures and run evals.
  - Skills are the "on-demand method" ([12:54](https://youtu.be/fnuNVFgLjHA?t=774)); Signal is "always-on" ([13:01](https://youtu.be/fnuNVFgLjHA?t=781)). Install with npx skills add arize-ai/arize-skills (as captioned, [36:57](https://youtu.be/fnuNVFgLjHA?t=2217)).
- **Loop:** detect → investigate (trace plus code path) → fix → verify.
- **Harness as a Judge** ([26:49](https://youtu.be/fnuNVFgLjHA?t=1609)): LLM-as-judge is "a fixed rubric" ([27:24](https://youtu.be/fnuNVFgLjHA?t=1644)) for known issues.
  - A harness judge runs agentically in a sandbox over the trace tree, with a one-sentence rubric and tool access, to catch the "unknown unknown" ([28:06](https://youtu.be/fnuNVFgLjHA?t=1686)). Example: checking user access rights against external systems.
  - Price rubric: pass if every product is "within the requested min price max price" range ([30:06](https://youtu.be/fnuNVFgLjHA?t=1806)).
- **Agent experiments** ([31:16](https://youtu.be/fnuNVFgLjHA?t=1876)): stand the dev agent up behind an endpoint, build a dataset of real failed traces (e.g. "call it 25" examples, [31:44](https://youtu.be/fnuNVFgLjHA?t=1904)), and score before and after with the production judge, including latency and cost.
  - In the fully autonomous version, the agent verifies its own PR before notifying you, e.g. "a 36% increase" on the evaluator ([34:31](https://youtu.be/fnuNVFgLjHA?t=2071)). This is an illustrative claim.
- **Getting started:** tracing takes "sub-10 minutes" ([35:43](https://youtu.be/fnuNVFgLjHA?t=2143)). A conference promo offers "Arise Pro" free ([38:07](https://youtu.be/fnuNVFgLjHA?t=2287)).

## Architecture
```mermaid
flowchart LR
  APP[Wonder Toys agent] --> TR[Arize traces]
  TR --> SIG[Signal always on, clusters failures]
  TR --> SK[Arize skills in Claude Code on demand]
  REPO[GitHub repo] --> SIG
  REPO --> SK
  SIG --> PR[Investigation and PR]
  SK --> PR
  PR --> EXP[Agent experiment on failure dataset]
  HJ[Harness as a judge rubric] --> EXP
  EXP --> HUM[Human code review]
```

## Evidence
- A planted bug in a demo app plus screenshots of an existing Signal setup. The 36% figure is presented as an example without method details.

## Lessons
- Pair trace data with repo access.
- Validate agent-proposed fixes against datasets of real failures before human review.

## Quotes
- "the failures that cost you are invisible at launch" ([5:10](https://youtu.be/fnuNVFgLjHA?t=310))
- "a fixed rubric" ([27:24](https://youtu.be/fnuNVFgLjHA?t=1644))

## Q&A
- Only fragments are captioned, e.g. the Git clone problem ([16:17](https://youtu.be/fnuNVFgLjHA?t=977)) and a reply about free-tier features (evaluators are available, but code evals are not, around 15:28).

## Our analysis: layered context for Mahdi
- **Software factories:** Harness-as-a-Judge plus failure-dataset experiments form a concrete verify gate for self-healing loops.
- **Caution:** largely a product pitch. The numbers are vendor claims.

## Key concepts
[[Self-improving agents]] · [[Observability]] · [[Agent skills]] · [[Harness as a judge]] · [[LLM as judge]] · [[Agent experiments]] · [[Failure datasets]] · [[Arize Signal]]

## Open questions
- How is Harness-as-a-Judge itself evaluated for reliability?

## References
- Talk: https://www.youtube.com/watch?v=fnuNVFgLjHA
