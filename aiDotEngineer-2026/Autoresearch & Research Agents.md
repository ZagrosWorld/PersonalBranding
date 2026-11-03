---
tags: [ai-engineer, agents, autoresearch, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 38
parent: Agents in Production
videos: 6
notebook: f1ab8857-cbab-47a1-b6ba-d8bdeeb82742
updated: 2026-11-03
---

# Autoresearch & Research Agents

## TL;DR
- Loops of propose-test-keep.
- Data access matters.
- Kernels are a target.

## Key ideas
1. **Search.** Related: [[Deep Research & Agentic Search]].

```mermaid
flowchart LR
  N0[W&B] --> N1[web data] --> N2[parameter golf] --> N3[GNN]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 6 videos; others marked uncovered. (inferred) = inferred mapping.

### [Your Agent's Biggest Lie: "I Searched the Web"](https://www.youtube.com/watch?v=btxGmN8RvNU)
- **Speaker:** Rafael Levi, Bright Data · **Date:** 2026-06-17
- Bright Data web data for agents.
- **Keywords:** web data

### [How Autoresearch is changing ML research](https://www.youtube.com/watch?v=iCj_ATyThvc)
- **Speaker:** Zhengyao Jiang, Weco · **Date:** 2026-07-16
- *Matched to this video by inference.*
- Weco optimization loops.
- **Keywords:** Weco

### [Autoresearch Made Our Models 3x Faster](https://www.youtube.com/watch?v=vrDvatGtIxs)
- **Speaker:** Tejas Bhakta, Morph · **Date:** 2026-09-26
- *Matched to this video by inference.*
- Agents writing GPU kernels.
- **Keywords:** kernels

### [An AI Research Agent That Runs Your Experiments](https://www.youtube.com/watch?v=hd7TOvmyAxU)
- **Speaker:** Tim Sweeney, Weights & Biases · **Date:** 2026-09-26
- W&B research agent.
- **Keywords:** W&B

### [Parameter Golf with AutoResearch](https://www.youtube.com/watch?v=7RFJRDYroic)
- **Speaker:** Vayum Arora, Zhengyao Jiang, Dixing Xu & Dhruv Srikanth, Weco AI · **Date:** 2026-10-11
- Parameter golf autoresearch.
- **Keywords:** parameter golf

### [Judge a Transaction by the Company It Keeps](https://www.youtube.com/watch?v=SHvwutPSeZg)
- **Speaker:** Somya Rai & MD Sharique, EXL · **Date:** 2026-10-13
- EXL GNN research.
- **Keywords:** GNN

## Shared themes and disagreements
- Shared: Loops of propose-test-keep.

## Glossary
| Term | Definition |
|---|---|
| Autoresearch | Agent-run experiment loops |

## Background and context

## References
- Videos: [btxGmN8RvNU](https://www.youtube.com/watch?v=btxGmN8RvNU) · [iCj_ATyThvc](https://www.youtube.com/watch?v=iCj_ATyThvc) · [vrDvatGtIxs](https://www.youtube.com/watch?v=vrDvatGtIxs) · [hd7TOvmyAxU](https://www.youtube.com/watch?v=hd7TOvmyAxU) · [7RFJRDYroic](https://www.youtube.com/watch?v=7RFJRDYroic) · [SHvwutPSeZg](https://www.youtube.com/watch?v=SHvwutPSeZg)
- Gemini notebook `f1ab8857-cbab-47a1-b6ba-d8bdeeb82742`
- Index: [[README]]
