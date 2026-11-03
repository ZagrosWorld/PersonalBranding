---
tags: [ai-engineer, agents, spec-driven, loops, on-device, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 24
parent: Agents in Production
videos: 7
notebook: 612c672d-850f-44dd-956c-696ff0e4418b
updated: 2026-11-03
---

# Spec-Driven Dev & Event Highlights

## TL;DR
- Specs before code fix vibe coding's missing SDLC.
- Spreadsheets need dedicated representations.
- Local models on phones are practical.

## Key ideas
1. **Specs.** Related: [[Coding Agents in Practice]].
2. **On-device.** Related: [[Small & On-Device Models]], [[Vision, TTS & MLX]].

```mermaid
flowchart LR
  R[Requirements] --> D[Design] --> W[Wireframes] --> C[Code]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini wrote "Kira" for Kiro and "Noo-Noo" for Nuno Campos; the vibe reel is uncovered; "Benji" local-first section mapped to Kitze by inference.

### [Spec-Driven Development: Agentic Coding at FAANG Scale and Quality](https://www.youtube.com/watch?v=HY_JyxAZsiE)
- **Speaker:** Al Harris, Amazon Kiro · **Date:** 2026-01-09
- Vibe coding lacks an SDLC; Kiro generates requirements, designs and wireframes before code.
- **Keywords:** spec-driven development

### [Running LLMs on your iPhone: 40 tok/s Gemma 4 with MLX — Adrien Grondin, Locally AI](https://www.youtube.com/watch?v=a2muGkT4WD4)
- **Speaker:** not named in metadata · **Date:** 2026-04-20
- Gemma 4 on iPhone/iPad/Mac via MLX, up to ~40 tok/s offline.
- **Keywords:** on-device

### [The End of Apps — Kitze, Sizzy.co](https://www.youtube.com/watch?v=4fntwuOoedA)
- **Speaker:** not named in metadata · **Date:** 2026-04-23
- *Matched to this video by inference.*
- Owning local data and memory beats cloud chat; self-host everything and feed it to agents.
- **Keywords:** local-first

### [2026 AI Engineer Vibe Reel](https://www.youtube.com/watch?v=gUMwt4-5kn0)
- **Speaker:** not named in metadata · **Date:** 2026-06-08
- Not covered in the notebook answer.

### [Think You Can Build a Game with AI? Think Again!](https://www.youtube.com/watch?v=grdoOC1BT1s)
- **Speaker:** Danielle An & David Hoe, Meta · **Date:** 2026-07-08
- Prompted games impress at first but novelty fades without depth.
- **Keywords:** AI games

### [Teaching Coding Agents to do Spreadsheets](https://www.youtube.com/watch?v=HEFSExa0xl0)
- **Speaker:** Nuno Campos, Witan Labs · **Date:** 2026-07-08
- Spreadsheet accuracy rose from 50% to 92%; multi-agent pipelines and SQL/XML/CSV views were dead ends.
- **Keywords:** spreadsheets

### [The Highest Loop](https://www.youtube.com/watch?v=Fva8hFosqyQ)
- **Speaker:** swyx · **Date:** 2026-10-16
- AI engineering is about loops; move up a loop for scale, down for reliability.
- **Keywords:** loops

## Shared themes and disagreements
- Tension: vibe coding vs. structured SDLC.

## Glossary
| Term | Definition |
|---|---|
| Spec-driven development | Writing specs first, then generating code |

## Background and context
- MLX is an array framework for machine learning on Apple silicon from Apple ML research ([ml-explore/mlx](https://github.com/ml-explore/mlx)).

## References
- Videos: [HY_JyxAZsiE](https://www.youtube.com/watch?v=HY_JyxAZsiE) · [a2muGkT4WD4](https://www.youtube.com/watch?v=a2muGkT4WD4) · [4fntwuOoedA](https://www.youtube.com/watch?v=4fntwuOoedA) · [gUMwt4-5kn0](https://www.youtube.com/watch?v=gUMwt4-5kn0) · [grdoOC1BT1s](https://www.youtube.com/watch?v=grdoOC1BT1s) · [HEFSExa0xl0](https://www.youtube.com/watch?v=HEFSExa0xl0) · [Fva8hFosqyQ](https://www.youtube.com/watch?v=Fva8hFosqyQ)
- https://github.com/ml-explore/mlx
- Gemini notebook `612c672d-850f-44dd-956c-696ff0e4418b`
- Index: [[README]]
