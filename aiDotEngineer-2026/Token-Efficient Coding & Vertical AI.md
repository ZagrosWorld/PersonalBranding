---
tags: [ai-engineer, agents, token-efficiency, vertical-ai, quality-gates, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 25
parent: Agents in Production
videos: 8
notebook: 63df8327-c3f6-4bb9-956e-fdca62367215
updated: 2026-11-03
---

# Token-Efficient Coding & Vertical AI

## TL;DR
- Cut irrelevant context before buying bigger models.
- Speculative decoding trades a draft model for speed.
- Vertical AI wins on proprietary data and ROI.

## Key ideas
1. **Tokens.** Related: [[Agent Context Limits & Speed]].
2. **Inference.** Related: [[Inference Engines & KV Cache]].

```mermaid
flowchart LR
  Repo --> Idx[Local search index] -->|relevant snippets| LLM
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini attributed the last section to Google; mapped to Atlassian by inference. Two videos uncovered.

### [Replacing 12K LoC with a 200 LoC Skill](https://www.youtube.com/watch?v=WE_Gnowy3uw)
- **Speaker:** David Gomes, Cursor · **Date:** 2026-04-30
- Not covered in the notebook answer.

### [We Cut 94% of AI Coding Tokens With a Local Code Index](https://www.youtube.com/watch?v=dRmWYHuIJxM)
- **Speaker:** Rajkumar Sakthivel, Tesco · **Date:** 2026-06-28
- Coding tools sent huge irrelevant context; a local search layer cut tokens.
- **Keywords:** local code index

### [How to build an AI-Native Health Company](https://www.youtube.com/watch?v=WJRdLNhrsLQ)
- **Speaker:** Dan Feng, Maven Clinic · **Date:** 2026-08-19
- Maven Clinic's AI-native pillars: internal adoption, product integration, and more.
- **Keywords:** AI-native health

### [Trading Desks to Clinical Trials: Parallels in Applied Vertical AI](https://www.youtube.com/watch?v=Yphdry8ttAQ)
- **Speaker:** Ayush Bhardwaj, Allos AI · **Date:** 2026-08-19
- Many enterprise agents fail to justify ROI; hard-to-find domain data (failed experiments) is the moat.
- **Keywords:** vertical AI

### [Agents Without Code: Skills, YAML, and Filesystems Replaced Python](https://www.youtube.com/watch?v=fjF8EKnxKCU)
- **Speaker:** Philipp Schmid, Google DeepMind · **Date:** 2026-09-14
- Not covered in the notebook answer.

### [Is Speculative Decoding Worth It? Profiling vLLM on NVIDIA Blackwell](https://www.youtube.com/watch?v=XTpyNrEgJQ4)
- **Speaker:** Akamai · **Date:** 2026-10-06
- Speculative decoding: a small draft model proposes tokens verified in one pass by the big model.
- **Keywords:** speculative decoding

### [How to Build Quality Gates into Agentic Coding Workflows](https://www.youtube.com/watch?v=-AKPRSYccJc)
- **Speaker:** Nnenna Ndukwe, Qodo AI · **Date:** 2026-10-11
- Quality can break in every SDLC phase; codify standards, repo rules and plan templates, verify locally.
- **Keywords:** quality gates

### [The SDLC You Build Yourself](https://www.youtube.com/watch?v=ojJXgXLUQFc)
- **Speaker:** Andy Wong, Andrei Bocan & Shane Wolf, Atlassian · **Date:** 2026-10-11
- *Matched to this video by inference.*
- Markdown instructions and worktrees isolate sub-agents; Jira coding agents with sandboxes and acceptance checklists.
- **Keywords:** custom SDLC

## Shared themes and disagreements
- Shared: efficiency and ROI over raw capability.

## Glossary
| Term | Definition |
|---|---|
| Speculative decoding | Draft-then-verify token generation |

## Background and context
- Google's engineering practices define code review as someone other than the author examining the code ([Google eng-practices](https://google.github.io/eng-practices/review/)).

## References
- Videos: [WE_Gnowy3uw](https://www.youtube.com/watch?v=WE_Gnowy3uw) · [dRmWYHuIJxM](https://www.youtube.com/watch?v=dRmWYHuIJxM) · [WJRdLNhrsLQ](https://www.youtube.com/watch?v=WJRdLNhrsLQ) · [Yphdry8ttAQ](https://www.youtube.com/watch?v=Yphdry8ttAQ) · [fjF8EKnxKCU](https://www.youtube.com/watch?v=fjF8EKnxKCU) · [XTpyNrEgJQ4](https://www.youtube.com/watch?v=XTpyNrEgJQ4) · [-AKPRSYccJc](https://www.youtube.com/watch?v=-AKPRSYccJc) · [ojJXgXLUQFc](https://www.youtube.com/watch?v=ojJXgXLUQFc)
- https://google.github.io/eng-practices/review/
- Gemini notebook `63df8327-c3f6-4bb9-956e-fdca62367215`
- Index: [[README]]
