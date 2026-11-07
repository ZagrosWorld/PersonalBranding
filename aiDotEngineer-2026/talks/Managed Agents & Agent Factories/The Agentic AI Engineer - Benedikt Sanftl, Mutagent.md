---
title: "The Agentic AI Engineer"
speaker: ["Benedikt Sanftl", "Burak (surname not in captions or metadata)"]
company: Mutagent
date: 2026-06-28
url: https://www.youtube.com/watch?v=pSto5YaNGUo
batch: "Managed Agents & Agent Factories"
format: two-speaker dialogue talk plus product demo (~34.5 min; recorded, no audience Q&A)
tags: [agent-lifecycle, eval-driven-development, diagnostics, failure-modes, spec-driven, offline-online-loops]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# The Agentic AI Engineer — Benedikt Sanftl & Burak (Mutagent)

Bene introduces himself as "CEO and co-founder of Mutagent" ([0:07](https://youtu.be/pSto5YaNGUo?t=7)); his full name comes from metadata. Burak says he is "the CTO of Mutagent" ([0:13](https://youtu.be/pSto5YaNGUo?t=13)); his surname is not available. The metadata lists only Sanftl. This is a vendor product talk. Caption issues: "Mutagen", "code code" (Claude Code), "cloud transcripts" (Claude transcripts) and "Agent AI engineer" are mis-captions. **Coverage:** I read all 784 available caption segments (0:01–34:43). There are no caption-free stretches of 10 s or more. The demo screen was not seen; part of the demo was a "pre-generated" artifact.

## TL;DR
- They apply agentic loops to building agents. The "offline loop" ([0:45](https://youtu.be/pSto5YaNGUo?t=45)) is build→eval→improve. The "online loop" ([0:55](https://youtu.be/pSto5YaNGUo?t=55)) is production traces→diagnose→optimize. Done manually, human review is "the bottleneck" ([1:53](https://youtu.be/pSto5YaNGUo?t=113)), and it doesn't scale to many agents.
- Stages:
  - Spec: responsibilities, decisions, context, tools, constraints, success criteria. "first create a spec" ([3:16](https://youtu.be/pSto5YaNGUo?t=196)).
  - Build: the spec is "isolated from the implementation" ([9:32](https://youtu.be/pSto5YaNGUo?t=572)), so you can switch harnesses. Their experience comes from "the last 3 years" of building agents ([10:08](https://youtu.be/pSto5YaNGUo?t=608)).
  - Eval: "eval-driven" development ([11:22](https://youtu.be/pSto5YaNGUo?t=682)), the analogue of TDD and a termination condition. A full suite comes from "discovery" in production ([13:03](https://youtu.be/pSto5YaNGUo?t=783)). Human review of "200" items is slow ([14:03](https://youtu.be/pSto5YaNGUo?t=843)).
  - Ship, then monitor with triggers.
  - Diagnose: root-cause analysis grouped by "root causes" ([19:45](https://youtu.be/pSto5YaNGUo?t=1185)).
  - Optimize: mutations, "automatically shipped" if evals are green ([22:49](https://youtu.be/pSto5YaNGUo?t=1369)).
- Eval quality:
  - Judge the "trajectory" ([15:30](https://youtu.be/pSto5YaNGUo?t=930)): context completeness and each tool output. The harness affects behaviour too.
  - Prefer "binary" criteria ([17:42](https://youtu.be/pSto5YaNGUo?t=1062)), because they are actionable.
  - The LLM judge must be "calibrated" ([18:10](https://youtu.be/pSto5YaNGUo?t=1090)) against run-to-run variance.
- Diagnosis at scale: over time, collect "code-checkable indicators" per failure mode ([21:02](https://youtu.be/pSto5YaNGUo?t=1262)). Reading millions of traces would cost more than the "execution itself" ([21:43](https://youtu.be/pSto5YaNGUo?t=1303)). Use "intelligent segmentation" for sampling ([22:04](https://youtu.be/pSto5YaNGUo?t=1324)), and run "auto research" style experiments to hit target scores ([22:36](https://youtu.be/pSto5YaNGUo?t=1356)).
- Product: it runs in your environment. Two agents are in research preview: an "evaluator agent" ([25:30](https://youtu.be/pSto5YaNGUo?t=1530)) and a "diagnostics agent" ([25:42](https://youtu.be/pSto5YaNGUo?t=1542)). An orchestrator runs in your coding harness, with connectors to "LangFuse" ([28:37](https://youtu.be/pSto5YaNGUo?t=1717)), JSONL exports and Slack/tickets. Output targets are a PR, MD agent files, or managed platforms.
- Demo: the `diagnose` command scopes to an agent or a skill. Output is an "HTML artifact" ([29:24](https://youtu.be/pSto5YaNGUo?t=1764)) with failure modes by frequency, multi-tier sampling ([30:22](https://youtu.be/pSto5YaNGUo?t=1822)), and a "recursive why chain" ([32:16](https://youtu.be/pSto5YaNGUo?t=1936)). An "assumptions block" ([32:34](https://youtu.be/pSto5YaNGUo?t=1954)) shows where the agent guessed without code access. You pick remedies, and the result is "a markdown" task for the coding agent ([33:50](https://youtu.be/pSto5YaNGUo?t=2030)).

## Architecture
```mermaid
flowchart LR
  SP[Spec] --> BU[Build any harness]
  BU --> EV[Evaluator agent eval suite]
  EV --> SH[Ship]
  SH --> TR[Prod traces Langfuse JSONL Slack]
  TR --> DG[Diagnostics agent sampling why chain]
  DG --> RM[Remedies and new evals]
  RM --> MD[Markdown task for coding agent]
  MD --> BU
  RM --> EV
```

## Evidence
- Demo only, partly pre-generated. No customer metrics.

## Lessons
- Turn learned failure modes into cheap code-checkable detectors, so trace diagnosis scales.

## Quotes
- "binary type of evals" are preferred (paraphrased around [17:42](https://youtu.be/pSto5YaNGUo?t=1062)). No other verbatim quote.

## Q&A
None. This is a two-speaker staged dialogue, not audience Q&A.

## Our analysis: layered context for Mahdi
- **Software factories:** this is the factory loop applied to agents themselves. The assumptions block is a nice honesty feature.
- **Reliable AI:** the calibration and binary-criteria advice is sound; the auto-ship-on-green step needs a strong suite.

## Key concepts (prospective pages)
[[Eval-driven development]] · [[Offline and online loops]] · [[Failure mode taxonomy]] · [[Trace sampling]] · [[Agent specs]] · [[LLM judge calibration]]

## Open questions
- What gate prevents an overfit eval suite from auto-shipping regressions?

## References
- Talk: https://www.youtube.com/watch?v=pSto5YaNGUo
