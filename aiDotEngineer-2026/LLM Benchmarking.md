---
tags: [ai-engineer, agents, benchmarking, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 45
parent: Agents in Production
videos: 10
notebook: 443e6ba7-4de6-44da-9097-3b7055a3ed5c
updated: 2026-11-03
---

# LLM Benchmarking

## TL;DR
- Benchmarks drift from reality.
- Use IRT and golden sets.
- Isolate harnesses.

## Key ideas
1. **Evals.** Related: [[Evaluating Vertical & Media AI]].

```mermaid
flowchart LR
  N0[benchmaxxing] --> N1[code retrieval] --> N2[hallucinations] --> N3[IRT]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 10 videos; others marked uncovered. (inferred) = inferred mapping.

### [Running LLMs locally: Practical LLM Performance on DGX Spark](https://www.youtube.com/watch?v=c5-kx2bwoCk)
- **Speaker:** Mozhgan Kabiri chimeh, NVIDIA · **Date:** 2026-04-09
- *Matched to this video by inference.*
- Isolated, repeatable local benchmarking harness.
- **Keywords:** harness

### [LLM codegen fails and how to stop 'em](https://www.youtube.com/watch?v=juoNbJiZUi0)
- **Speaker:** Danilo Campos, PostHog · **Date:** 2026-04-30
- *Matched to this video by inference.*
- Post-run interrogation catches tool/config errors.
- **Keywords:** interrogation

### [Benchmarking semantic code retrieval on Claude Code](https://www.youtube.com/watch?v=zKk7sDMGDEQ)
- **Speaker:** Kuba Rogut, Turbopuffer · **Date:** 2026-06-03
- Benchmarking semantic code retrieval in Claude Code.
- **Keywords:** code retrieval

### [The Art & Science of Benchmarking Agents](https://www.youtube.com/watch?v=iNkFlCiij0U)
- **Speaker:** Vincent Chen, Snorkel AI · **Date:** 2026-06-04
- Meta-evaluation and benchmark design.
- **Keywords:** benchmark design

### [Stop AI Agent Hallucinations: 5 Techniques + Production Patterns](https://www.youtube.com/watch?v=vJukHCIv7Ck)
- **Speaker:** Elizabeth Fuentes, AWS · **Date:** 2026-07-11
- Five techniques beyond prompting to stop hallucinations.
- **Keywords:** hallucinations

### [Stop Evaluating Models Like It's the 50s](https://www.youtube.com/watch?v=O3FEoMYvUf8)
- **Speaker:** Alejandro Vidal, Mindmakers · **Date:** 2026-07-13
- Item response theory for LLM evals.
- **Keywords:** IRT

### [When Will The Benchmaxxing Plague End?](https://www.youtube.com/watch?v=-npY6XjM8CQ)
- **Speaker:** Nick Heiner, Surge AI · **Date:** 2026-08-02
- Benchmaxxing: scores diverge from real usefulness.
- **Keywords:** benchmaxxing

### [Benchmarking Coding Agents on New vs Legacy Codebases](https://www.youtube.com/watch?v=7vn4WpqNpck)
- **Speaker:** Denys Linkov, Wisedocs · **Date:** 2026-08-08
- *Matched to this video by inference.*
- Agents struggle on legacy codebases; tech debt compounds.
- **Keywords:** legacy

### [How a Trading Firm Ships New AI Models the Same Day](https://www.youtube.com/watch?v=aGIUg8zKI8A)
- **Speaker:** Noyan Tokgozoglu, Optiver · **Date:** 2026-10-27
- Same-day model adoption via golden sets.
- **Keywords:** golden sets

### [Stop Guessing Your vLLM Config: Benchmarking LLMs on Runpod](https://www.youtube.com/watch?v=P_0_Th_ZzIg)
- **Speaker:** Chris Vela, Runpod · **Date:** 2026-10-28
- vLLM config benchmarking on RunPod.
- **Keywords:** vLLM

## Shared themes and disagreements
- Shared: Benchmarks drift from reality.

## Glossary
| Term | Definition |
|---|---|
| IRT | Test-design paradigm measuring latent ability |

## Background and context
- IRT "is a paradigm for the design, analysis, and scoring of tests" ([Wikipedia](https://en.wikipedia.org/wiki/Item_response_theory)).

## References
- Videos: [c5-kx2bwoCk](https://www.youtube.com/watch?v=c5-kx2bwoCk) · [juoNbJiZUi0](https://www.youtube.com/watch?v=juoNbJiZUi0) · [zKk7sDMGDEQ](https://www.youtube.com/watch?v=zKk7sDMGDEQ) · [iNkFlCiij0U](https://www.youtube.com/watch?v=iNkFlCiij0U) · [vJukHCIv7Ck](https://www.youtube.com/watch?v=vJukHCIv7Ck) · [O3FEoMYvUf8](https://www.youtube.com/watch?v=O3FEoMYvUf8) · [-npY6XjM8CQ](https://www.youtube.com/watch?v=-npY6XjM8CQ) · [7vn4WpqNpck](https://www.youtube.com/watch?v=7vn4WpqNpck) · [aGIUg8zKI8A](https://www.youtube.com/watch?v=aGIUg8zKI8A) · [P_0_Th_ZzIg](https://www.youtube.com/watch?v=P_0_Th_ZzIg)
- https://en.wikipedia.org/wiki/Item_response_theory
- Gemini notebook `443e6ba7-4de6-44da-9097-3b7055a3ed5c`
- Index: [[README]]
