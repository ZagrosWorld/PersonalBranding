---
title: "Anthropic Workshop: Build Agents That Run for Hours"
speaker: ["Ash Prabaker", "Andrew Wilson"]
company: Anthropic
date: 2026-05-18
url: https://www.youtube.com/watch?v=mR-WAvEPRwE
batch: "Claude Agent SDK & Production Agents"
format: "workshop (~75 min: ~40 min talk plus ~35 min Q&A)"
tags: [long-running-agents, generator-evaluator, planner, contracts, harness-evolution, claude-agent-sdk, ralph-loop]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# Build Agents That Run for Hours — Ash Prabaker & Andrew Wilson (Anthropic)

They introduce themselves as "Ash" ([0:14](https://youtu.be/mR-WAvEPRwE?t=14)) and Andrew of Anthropic's applied AI team; Andrew is a London-based solution architect ([1:32](https://youtu.be/mR-WAvEPRwE?t=92)). Surnames come from metadata. Captions write Cloud Code or code code for Claude Code, "meter" for METR, and "six-fency" for sycophancy. Some model names in the history (e.g. "Opus 3.7", "Opus 3.5") are probably caption or speaker slips for Sonnet 3.7/3.5; unverified. **Coverage:** all 2,222 available caption segments read (0:14–75:24). Caption-free stretches: 17:17–17:28, 45:34–45:45 and 73:09–73:25; cause unknown, not audio-checked. Audience questions are captioned partly verbatim.

## TL;DR
- The blog post behind the talk is about "5 6 hour" plus runs ([0:38](https://youtu.be/mR-WAvEPRwE?t=38)). Quoting "Boris" ([1:59](https://youtu.be/mR-WAvEPRwE?t=119)): a year ago Claude ran about 20 minutes; now days.
- Three obstacles:
  - Context: amnesia, context rot, and context "anxiety" ([3:08](https://youtu.be/mR-WAvEPRwE?t=188)).
  - Planning: one-shotting or half-built features.
  - Self-judgment: models are "sycophantic" ([3:42](https://youtu.be/mR-WAvEPRwE?t=222)) about their own work.
- The METR "meter chart" ([4:25](https://youtu.be/mR-WAvEPRwE?t=265)) shows 50%-task horizon with a minimal scaffold, from about 1 hour to "12 hours" ([4:41](https://youtu.be/mR-WAvEPRwE?t=281)) with Opus 4.6. Model and harness are "co-evolving" ([5:55](https://youtu.be/mR-WAvEPRwE?t=355)).
- History:
  - Claude Code in "February 2025" ([6:35](https://youtu.be/mR-WAvEPRwE?t=395)) as an experiment to inform model training; then Claude 4, GA and the SDK.
  - The "Ralph Wiggum" technique ([7:59](https://youtu.be/mR-WAvEPRwE?t=479)) by Geoffrey "Huntley" ([8:05](https://youtu.be/mR-WAvEPRwE?t=485)): "better to fail predictably" ([9:06](https://youtu.be/mR-WAvEPRwE?t=546)). The Claude Code plugin version runs in one session with max iterations, a "safe word" ([9:38](https://youtu.be/mR-WAvEPRwE?t=578)) and a stop hook.
  - Sonnet 4.5 became context-aware. Claude Code 2.0 added "checkpoints" ([10:14](https://youtu.be/mR-WAvEPRwE?t=614)). The Code SDK was renamed the Agent SDK, with about "30 hours" runs ([10:43](https://youtu.be/mR-WAvEPRwE?t=643)).
  - Opus 4.5 plans, Sonnet executes. Skills bring "progressive disclosure" ([11:22](https://youtu.be/mR-WAvEPRwE?t=682)), plus "programmatic tool" calling ([11:46](https://youtu.be/mR-WAvEPRwE?t=706)).
  - The first long-running harness: an initializer writes "Featurelist.json" ([12:48](https://youtu.be/mR-WAvEPRwE?t=768)), because models overwrite markdown more than JSON. Then a loop of bearings, init script, one feature, "Puppeteer" verification ([13:46](https://youtu.be/mR-WAvEPRwE?t=826)), commit, fresh context.
  - Opus/Sonnet 4.6, "agent teams" ([15:04](https://youtu.be/mR-WAvEPRwE?t=904)), server-side compaction, "1 million" context GA ([15:40](https://youtu.be/mR-WAvEPRwE?t=940)). Full apps now take "3 to 5 hours" ([16:26](https://youtu.be/mR-WAvEPRwE?t=986)).
- **Ash's pattern**, GAN-inspired ([18:45](https://youtu.be/mR-WAvEPRwE?t=1125)): the generator builds and a separate evaluator tests live with "playwright" ([19:17](https://youtu.be/mR-WAvEPRwE?t=1157)).
  - Why it doesn't "rubber stamp" ([19:46](https://youtu.be/mR-WAvEPRwE?t=1186)): tuning a standalone critic to be harsh is "tractable" ([20:09](https://youtu.be/mR-WAvEPRwE?t=1209)); making the builder self-critical is not.
  - Taste rubric: design, "originality", craft, functionality ([21:46](https://youtu.be/mR-WAvEPRwE?t=1306)), weighted to design and originality, with few-shot calibration against "purple gradients" ([22:08](https://youtu.be/mR-WAvEPRwE?t=1328)). It "pivots" ([23:07](https://youtu.be/mR-WAvEPRwE?t=1387)), throwing work away and restarting instead of patching.
  - Add a "planner" ([23:57](https://youtu.be/mR-WAvEPRwE?t=1437)) that writes high-level sprints, not granular technical details, because errors "cascade" ([24:37](https://youtu.be/mR-WAvEPRwE?t=1477)).
  - Generator and evaluator "negotiate what done actually means" ([25:20](https://youtu.be/mR-WAvEPRwE?t=1520)) as a contract via files. The evaluator grades against the contract, which Ralph never had.
- **Demo:** a retro game maker. The solo run looked done, but play mode didn't respond to keys.
  - The harness run cost about "200 bucks, 6" hours ([29:02](https://youtu.be/mR-WAvEPRwE?t=1742)) and named itself "Retro Forge" ([29:09](https://youtu.be/mR-WAvEPRwE?t=1749)). It had a "54-color" palette ([29:33](https://youtu.be/mR-WAvEPRwE?t=1773)), an AI level assistant, and a "debug HUD" ([30:39](https://youtu.be/mR-WAvEPRwE?t=1839)) for the evaluator.
  - The evaluator caught FastAPI "route ordering" ([31:31](https://youtu.be/mR-WAvEPRwE?t=1891)) and a delete-key bug. There were "27 contract" criteria ([32:15](https://youtu.be/mR-WAvEPRwE?t=1935)).
- Out of the box Claude is a bad QA agent: it defers fixes ("might take 2 weeks" [33:08](https://youtu.be/mR-WAvEPRwE?t=1988)). The craft is "reading the traces" ([33:35](https://youtu.be/mR-WAvEPRwE?t=2015)).
- Simplifying for Opus 4.6 (and "Mythos"-level models, [34:32](https://youtu.be/mR-WAvEPRwE?t=2072)):
  - Dropped context resets.
  - Sprint decomposition is optional, with a "2-hour" continuous build ([35:28](https://youtu.be/mR-WAvEPRwE?t=2128)).
  - The evaluator runs at the end.
  - The simplified run cost about half. Example: a "DAW" ([37:04](https://youtu.be/mR-WAvEPRwE?t=2224)) with bad music, since Claude can't hear.
- Tips: "auto mode" ([38:15](https://youtu.be/mR-WAvEPRwE?t=2295)), custom sub-agents, Playwright or Claude for Chrome MCP, skills for rubrics. "Five things" ([38:54](https://youtu.be/mR-WAvEPRwE?t=2334)):
  - "self-evaluation, very much a trap" ([39:00](https://youtu.be/mR-WAvEPRwE?t=2340)).
  - Compaction ≠ coherence.
  - Structured hand-offs.
  - Subjective quality is gradable.
  - Read the traces.

## Q&A (selected)
- Evaluator tuning is meant to be reusable across projects.
- "smart zone" ([41:38](https://youtu.be/mR-WAvEPRwE?t=2498)): with the 1M context and 4.6 they moved to one continuous session with compaction. "context rot" ([43:21](https://youtu.be/mR-WAvEPRwE?t=2601)) is seen as a temporary model failing.
- Claude for "Chrome MCP" ([44:26](https://youtu.be/mR-WAvEPRwE?t=2666)) vs Playwright. Watching runs reflects a trust gap.
- Models readily "throw away" ([47:09](https://youtu.be/mR-WAvEPRwE?t=2829)) work and restart when the evaluator blocks.
- The planner stays out of the loop; the spec is re-inserted into sessions.
- Brownfield persistence: JSON "breadcrumbs" ([55:13](https://youtu.be/mR-WAvEPRwE?t=3313)) log and docs for future humans or agents.
- Agent teams vs generator-critic: overlapping. The SDK runs in the cloud without "caffeinate" ([58:12](https://youtu.be/mR-WAvEPRwE?t=3492)).
- Giving the critic the generator's traces causes "muddying" ([60:27](https://youtu.be/mR-WAvEPRwE?t=3627)); let it judge the output.
- Traceability: mostly "by hand" ([62:00](https://youtu.be/mR-WAvEPRwE?t=3720)), with Claude as a first pass.
- Team ownership is ad hoc (e.g. "Prithvi" [66:29](https://youtu.be/mR-WAvEPRwE?t=3989)).
- "Mercedes" ([67:42](https://youtu.be/mR-WAvEPRwE?t=4062)) asked about sprint reviews: hooks can add them, but the goal is autonomy. Run "10 generations" ([70:08](https://youtu.be/mR-WAvEPRwE?t=4208)), study the failures, fix the harness.
- Best suited to greenfield work.
- Empathy: navigating with "eyes closed" ([74:03](https://youtu.be/mR-WAvEPRwE?t=4443)), as when building Claude for Chrome.

## Architecture
```mermaid
flowchart LR
  P[One line prompt] --> PL[Planner high level sprints spec]
  PL --> G[Generator]
  G <--> C[Contract files negotiate done]
  C <--> E[Evaluator Playwright rubric]
  E --> G
  G --> FS[File system state JSON breadcrumbs]
  E --> OUT[Scored app]
```

## Evidence
- Two demo apps with costs and times, plus the METR chart and internal anecdotes. No controlled comparisons beyond solo vs harness on one prompt.

## Lessons
- Separate builder and critic contexts. Negotiate testable contracts. Calibrate taste rubrics with examples. Retire scaffolding as models improve.

## Quotes
- "self-evaluation, very much a trap" ([39:00](https://youtu.be/mR-WAvEPRwE?t=2340))

## Our analysis: layered context for Mahdi
- **Software factories:** a PM, IC and QA org mapped onto agents, with contracts as the interface. This is a clean factory design and pairs well with the Bug Hunter and adversarial-review patterns in batch 15.
- **Reliable AI, a critical view:** the reliability evidence is anecdotal and costly ($200 per run). The rubrics encode one team's taste.

## Key concepts (prospective pages)
[[Generator-evaluator harness]] · [[Sprint contracts]] · [[Ralph loop]] · [[Context anxiety]] · [[Taste rubric]] · [[Initializer agent]] · [[Reading traces]]

## Open questions
- How often do 10 parallel generations succeed now? How do they detect a contract that is too weak?

## References
- Talk: https://www.youtube.com/watch?v=mR-WAvEPRwE
