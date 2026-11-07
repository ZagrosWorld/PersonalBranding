---
title: "Why Your Agent Disagrees With Itself (And What To Do About It)"
speaker: ["Diane Lin"]
company: Datadog
date: 2026-07-19
url: https://www.youtube.com/watch?v=wEc9aG7cRQc
batch: "Personal Agents & Agent Consistency"
format: talk (~25 min, no Q&A in captions)
tags: [consistency, active-learning, query-by-committee, episodic-memory, semantic-memory, security-triage, evaluation]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# Why Your Agent Disagrees With Itself — Diane Lin (Datadog)

Captions render her name "Dyan Huang Lin" (0:02); name per metadata. Background as she states: PhD at "Imperial College London" ([0:26](https://youtu.be/wEc9aG7cRQc?t=26)) on continual learning, MIT with Josh "Tenenbaum" ([0:33](https://youtu.be/wEc9aG7cRQc?t=33)), early "Alexa" QA scientist ([0:42](https://youtu.be/wEc9aG7cRQc?t=42)–[0:49](https://youtu.be/wEc9aG7cRQc?t=49)), "Vicarious" ([0:58](https://youtu.be/wEc9aG7cRQc?t=58)), "Zscaler" ([1:20](https://youtu.be/wEc9aG7cRQc?t=80)); co-founded a SOC alert-triage company ("Chrome innate" as captioned, [1:55](https://youtu.be/wEc9aG7cRQc?t=115); real name unverified) "acquired by Data Dog" ([1:59](https://youtu.be/wEc9aG7cRQc?t=119)); now leads "self-evolved agent" work ([2:07](https://youtu.be/wEc9aG7cRQc?t=127)). Caption issues: naughty/natives ≈ negative (as captioned, ~7:40); "2.5" ([12:37](https://youtu.be/wEc9aG7cRQc?t=757)) almost certainly = 0.5 probability. **Coverage:** all 587 available caption segments (0:02–25:31) read; one caption-free stretch 16:03–16:21 (cause unknown, audio not checked; around the start of the hotel-policy example). Slides not seen. No Q&A captioned.

## TL;DR
- Problem: same model, same input, "semantically different output" ([2:55](https://youtu.be/wEc9aG7cRQc?t=175)) — not mere wording. Not just the "stochastic nature of LM" ([3:03](https://youtu.be/wEc9aG7cRQc?t=183)).
- Examples: hotel-review "sentiment analysis" ([3:16](https://youtu.be/wEc9aG7cRQc?t=196)) occasionally flips, so evals must be repeated "multiple times" ([3:57](https://youtu.be/wEc9aG7cRQc?t=237)); security triage of a failed login to a "Gmail" account from a suspicious IP ([4:52](https://youtu.be/wEc9aG7cRQc?t=292)) flip-flops benign/suspicious ([5:18](https://youtu.be/wEc9aG7cRQc?t=318)). Inconsistency is "a trust issue" ([5:36](https://youtu.be/wEc9aG7cRQc?t=336)) and loses a "POC bake-off" ([5:41](https://youtu.be/wEc9aG7cRQc?t=341)).
- Root cause: flipping points sit at the decision boundary, the "gray zone" ([6:31](https://youtu.be/wEc9aG7cRQc?t=391)); experts disagree too — "there's no right or wrong" answer ([7:29](https://youtu.be/wEc9aG7cRQc?t=449)), it depends on company policy and missing information (e.g. did the attacker pass "MFA", [8:54](https://youtu.be/wEc9aG7cRQc?t=534)). "it's not your AI agent's fault" ([10:27](https://youtu.be/wEc9aG7cRQc?t=627)); the agent exposes existing ambiguity.
- Find the gray zone with "active learning" ([11:09](https://youtu.be/wEc9aG7cRQc?t=669)): uncertainty sampling (probability near 0.5, captioned "2.5", [12:37](https://youtu.be/wEc9aG7cRQc?t=757)) or "query by" committee ([12:57](https://youtu.be/wEc9aG7cRQc?t=777)) — multiple models or runs, flag disagreement. For LLMs she recommends disagreement over self-reported uncertainty, which she found unreliable (the LLM doesn't know what it doesn't know, paraphrase ~14:40).
- Instead of retraining ("fine-tuning model is expensive", [15:47](https://youtu.be/wEc9aG7cRQc?t=947)), augment with "semantic and episodic memory" ([16:03](https://youtu.be/wEc9aG7cRQc?t=963)). Semantic: distilled policy/domain rules, e.g. "password spray" ([17:05](https://youtu.be/wEc9aG7cRQc?t=1025)) without successful login = benign, with success = malicious — this helps "sharpen your decision boundary" ([17:50](https://youtu.be/wEc9aG7cRQc?t=1070)) for humans too. Episodic: retrieve similar past labelled cases and follow them; resolves "recurring" cases automatically ([19:28](https://youtu.be/wEc9aG7cRQc?t=1168)), useful for recurring false positives. They are "complementary" ([20:10](https://youtu.be/wEc9aG7cRQc?t=1210)): episodic first, unresolved to human review, humans distil into semantic memory.
- Benefits: consistency, efficient QC on a subset, adaptation to each customer.

## Evidence
- "93 alerts" run three times ([22:28](https://youtu.be/wEc9aG7cRQc?t=1348)): "a quarter" flip-flopped without the method ([22:38](https://youtu.be/wEc9aG7cRQc?t=1358)); with episodic memory "about 15%" became consistent ([22:50](https://youtu.be/wEc9aG7cRQc?t=1370)); "10%" still flipped ([22:55](https://youtu.be/wEc9aG7cRQc?t=1375)), sent to human review. Small sample, single setup, no confidence intervals or baselines beyond this.

## Architecture
```mermaid
flowchart LR
  IN[Alert or item] --> R[Run agent N times or models]
  R -->|agree| OUT[Verdict]
  R -->|disagree| EP[Episodic memory similar past cases]
  EP -->|resolved| OUT
  EP -->|still flips| H[Human review]
  H --> SM[Semantic memory policy rules]
  SM --> R
  H --> EP
```

## Lessons
- Treat disagreement across runs as a labelling and missing-information signal; route only it to humans.

## Quotes
- "the model disagreement isn't a bug," ([24:16](https://youtu.be/wEc9aG7cRQc?t=1456))
- "fine-tuning isn't your only option." ([24:30](https://youtu.be/wEc9aG7cRQc?t=1470))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: a disciplined, evidence-backed recipe — repeat-run evals plus committee disagreement as a QC sampler.
- Librarian lens: semantic memory as a cataloguing policy manual, episodic memory as precedent files; mirrors authority control for ambiguous cases.

## Key concepts
[[Agent consistency]] · [[Decision boundary]] · [[Active learning]] · [[Query by committee]] · [[Episodic memory]] · [[Semantic memory]] · [[Repeated evaluation]]

## Open questions
- How many runs are needed to detect flips reliably, and at what cost?

## References
- Talk: https://www.youtube.com/watch?v=wEc9aG7cRQc
