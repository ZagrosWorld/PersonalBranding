---
tags: [ai-engineer, agents, code-review, context-engine, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 26
parent: Agents in Production
videos: 11
notebook: 7c4c54a7-fde6-454a-ac77-99eaa10cf9df
updated: 2026-11-03
---

# AI Code Review

## TL;DR
- Review must scale with agent volume.
- Context engines feed review agents.
- Whether to read AI code is a continuum.

## Key ideas
1. **Review.** Related: [[Pull Requests & Decision Records]], [[Systems Thinking Over Code]].

```mermaid
flowchart LR
  PR --> CE[Context engine] --> RA[Review agents] --> H[Human decision]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini wrote "Alex Volov", "Haral"; metadata used. Five videos uncovered.

### [Should AI Engineers Still Read Code in 2026? The Z/L Continuum](https://www.youtube.com/watch?v=ZpK5PWX2YRM)
- **Speaker:** Alex Volkov, ThursdAI · **Date:** 2026-07-10
- Divide between "code is free, don't read it" and "always read"; METR-style long tasks shift the debate.
- **Keywords:** Z/L continuum

### [How to Kill the Code Review](https://www.youtube.com/watch?v=YgEv7IQzGdM)
- **Speaker:** Ankit Jain, Aviator · **Date:** 2026-08-17
- Not covered in the notebook answer.

### [How to Generate Mergeable Code with a Context Engine](https://www.youtube.com/watch?v=qdAkxLoYNI8)
- **Speaker:** Peter Werry, Unblocked · **Date:** 2026-08-27
- A context engine delivers scattered tribal knowledge to humans and agents.
- **Keywords:** context engine

### [Building uReview, Uber’s Multi-Agent Code Review Engine](https://www.youtube.com/watch?v=EL123UNokkI)
- **Speaker:** Will Bond & Ameya Ketkar, Uber · **Date:** 2026-08-28
- Uber review waits grew at scale; built uReview applying consistent rules across monorepos.
- **Keywords:** uReview

### [The Design-Code Roundtrip That Isn't](https://www.youtube.com/watch?v=NW-jwOVr32w)
- **Speaker:** Jonathan Gordon, ReWeaver AI · **Date:** 2026-09-10
- Bidirectional design-code roundtrip between Figma and code with provenance.
- **Keywords:** design-code

### [Your Agreements Are a Database You Can't Query](https://www.youtube.com/watch?v=_gvamfT8H-w)
- **Speaker:** Hiral Shah, Docusign & Sean Sodha, NVIDIA · **Date:** 2026-09-16
- DocuSign handles ~1M agreements/day; agreement data is trapped and unqueryable.
- **Keywords:** agreements

### [Rebuilding CI for AI-Scale Commit Volume](https://www.youtube.com/watch?v=7b9tov5Uc5s)
- **Speaker:** Gautam Korlam, Sonar · **Date:** 2026-10-14
- Not covered in the notebook answer.

### [How to Build an AI Code Review Agent](https://www.youtube.com/watch?v=4UtrRVtUN_g)
- **Speaker:** Daksh Gupta, Greptile · **Date:** 2026-10-26
- Not covered in the notebook answer.

### [How Anthropic Merges 30,000 Code Changes a Day](https://www.youtube.com/watch?v=AnsXWH2_EBU)
- **Speaker:** Manish Kapur, Sonar & Addy Osmani, Anthropic · **Date:** 2026-10-28
- Not covered in the notebook answer.

### [Catch the Bugs Your Code Review Misses](https://www.youtube.com/watch?v=wP3P89YB9fA)
- **Speaker:** Killian Carlsen-Phelan & Taylor Luttrell-Williams, Sonar · **Date:** 2026-10-29
- Not covered in the notebook answer.

### [I Made a Fruit Fly Review My Code](https://www.youtube.com/watch?v=geMAe-PLJF4)
- **Speaker:** Nick Nisi, WorkOS · **Date:** 2026-11-01
- Tongue-in-cheek: a fruit-fly connectome trained by reward smells to review JavaScript.
- **Keywords:** experiment

## Shared themes and disagreements
- Tension: zero inspection vs. reading every line.

## Glossary
| Term | Definition |
|---|---|
| Context engine | System supplying org knowledge to agents |

## Background and context
- Google's guide states code review is used to maintain the quality of code and products ([Google eng-practices](https://google.github.io/eng-practices/review/)).

## References
- Videos: [ZpK5PWX2YRM](https://www.youtube.com/watch?v=ZpK5PWX2YRM) · [YgEv7IQzGdM](https://www.youtube.com/watch?v=YgEv7IQzGdM) · [qdAkxLoYNI8](https://www.youtube.com/watch?v=qdAkxLoYNI8) · [EL123UNokkI](https://www.youtube.com/watch?v=EL123UNokkI) · [NW-jwOVr32w](https://www.youtube.com/watch?v=NW-jwOVr32w) · [_gvamfT8H-w](https://www.youtube.com/watch?v=_gvamfT8H-w) · [7b9tov5Uc5s](https://www.youtube.com/watch?v=7b9tov5Uc5s) · [4UtrRVtUN_g](https://www.youtube.com/watch?v=4UtrRVtUN_g) · [AnsXWH2_EBU](https://www.youtube.com/watch?v=AnsXWH2_EBU) · [wP3P89YB9fA](https://www.youtube.com/watch?v=wP3P89YB9fA) · [geMAe-PLJF4](https://www.youtube.com/watch?v=geMAe-PLJF4)
- https://google.github.io/eng-practices/review/
- Gemini notebook `7c4c54a7-fde6-454a-ac77-99eaa10cf9df`
- Index: [[README]]
