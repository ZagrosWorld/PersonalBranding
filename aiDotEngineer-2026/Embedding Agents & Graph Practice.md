---
tags: [ai-engineer, agents, embeddings, graphs, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 36
parent: Agents in Production
videos: 11
notebook: a48c4430-ec74-48be-9562-ca7dac023dd9
updated: 2026-11-03
---

# Embedding Agents & Graph Practice

## TL;DR
- Small composable tools.
- Trace MCP usage.
- Graphs need practice.

## Key ideas
1. **Graphs.** Related: [[Context Graphs & Structured Retrieval]].

```mermaid
flowchart LR
  N0[MCP traces] --> N1[vLLM] --> N2[enterprise] --> N3[HTML]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 7 videos; others marked uncovered. (inferred) = inferred mapping.

### [A Piece of Pi: Embedding The OpenClaw Coding Agent In Your Product](https://www.youtube.com/watch?v=vAIDdLKB6-w)
- **Speaker:** Matthias Luebken, Tavon · **Date:** 2026-05-11
- *Matched to this video by inference.*
- Unix-style small tools for agents.
- **Keywords:** Unix

### [A Genius With Amnesia](https://www.youtube.com/watch?v=jVjt-2g8NMY)
- **Speaker:** Victor Savkin, Nx · **Date:** 2026-06-25
- Not covered in the notebook answer.

### [HTML is All You Need (for Agents to Make Graphics)](https://www.youtube.com/watch?v=JRTAtZ5iBkU)
- **Speaker:** Amol Kapoor, Nori · **Date:** 2026-06-28
- Nori: agents generating HTML.
- **Keywords:** HTML

### [A Practitioner's Guide to Graphs](https://www.youtube.com/watch?v=3ySF0I5iE_0)
- **Speaker:** Tim Ainge, Good Collective · **Date:** 2026-07-18
- Graphs in practice.
- **Keywords:** graphs

### [Morgan Stanley's ALPHALAB: Multi-Agent Research Across Optimization Domains](https://www.youtube.com/watch?v=kiqubc5b5Yo)
- **Speaker:** Brendan Rappazzo · **Date:** 2026-07-29
- Morgan Stanley graph/embedding practice.
- **Keywords:** enterprise

### [The Death of Developer Advocates](https://www.youtube.com/watch?v=Lrw0jqBNaw0)
- **Speaker:** Stephanie Jarmak, Sourcegraph · **Date:** 2026-08-26
- *Matched to this video by inference.*
- DevRel agents and MCP traces.
- **Keywords:** MCP traces

### [Two Bugs That Hid in Plain Sight: A vLLM Debugging Detective Story](https://www.youtube.com/watch?v=btxG75rNJC4)
- **Speaker:** Asaf Gardin & Yuval Belfer · **Date:** 2026-09-19
- Hunting vLLM bugs.
- **Keywords:** vLLM

### [We Let Claude Code and Codex Race Human Researchers](https://www.youtube.com/watch?v=oVsEddfhdxc)
- **Speaker:** Elie Bakouch, Prime Intellect · **Date:** 2026-09-26
- Not covered in the notebook answer.

### [AI Coding Agents Are Breaking Big Codebases](https://www.youtube.com/watch?v=Bdrs3uAX0_M)
- **Speaker:** Dan Adler, Sourcegraph · **Date:** 2026-10-04
- Not covered in the notebook answer.

### [AI Cut Our Research Time From 7 Days to 15 Minutes](https://www.youtube.com/watch?v=uA4ah-dVHvU)
- **Speaker:** Gareth Yoder, Vanguard · **Date:** 2026-10-21
- Not covered in the notebook answer.

### [AI Writes Code Faster Than Your Team Can Review It](https://www.youtube.com/watch?v=-X3yXTwGs9A)
- **Speaker:** Andrew Norrish, Sourcegraph · **Date:** 2026-11-02
- *Matched to this video by inference.*
- Code review with code-intel.
- **Keywords:** code review

## Shared themes and disagreements
- Shared: Small composable tools.

## Glossary
| Term | Definition |
|---|---|
| MCP | Standard for connecting AI apps to systems |

## Background and context
- Unix philosophy is summarized as "Do One Thing and Do It Well" ([Wikipedia](https://en.wikipedia.org/wiki/Unix_philosophy)).

## References
- Videos: [vAIDdLKB6-w](https://www.youtube.com/watch?v=vAIDdLKB6-w) · [jVjt-2g8NMY](https://www.youtube.com/watch?v=jVjt-2g8NMY) · [JRTAtZ5iBkU](https://www.youtube.com/watch?v=JRTAtZ5iBkU) · [3ySF0I5iE_0](https://www.youtube.com/watch?v=3ySF0I5iE_0) · [kiqubc5b5Yo](https://www.youtube.com/watch?v=kiqubc5b5Yo) · [Lrw0jqBNaw0](https://www.youtube.com/watch?v=Lrw0jqBNaw0) · [btxG75rNJC4](https://www.youtube.com/watch?v=btxG75rNJC4) · [oVsEddfhdxc](https://www.youtube.com/watch?v=oVsEddfhdxc) · [Bdrs3uAX0_M](https://www.youtube.com/watch?v=Bdrs3uAX0_M) · [uA4ah-dVHvU](https://www.youtube.com/watch?v=uA4ah-dVHvU) · [-X3yXTwGs9A](https://www.youtube.com/watch?v=-X3yXTwGs9A)
- https://en.wikipedia.org/wiki/Unix_philosophy
- Gemini notebook `a48c4430-ec74-48be-9562-ca7dac023dd9`
- Index: [[README]]
