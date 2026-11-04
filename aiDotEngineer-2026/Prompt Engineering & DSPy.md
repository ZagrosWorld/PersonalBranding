---
tags: [prompt-engineering, dspy, context-engineering, skills, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 83
parent: Context Engineering & Prompting
videos: 10
notebook: f9a27a4c-7093-4278-a6a8-5cb6e1493a8e
updated: 2026-11-04
---

# Prompt Engineering & DSPy

## TL;DR
- **The prompt is a punch card:** models surge, but the interface is still a single batch text box. Prompt tricks are "incantations".
- **DSPy:** signatures, modules, adapters and optimizers (GEPA) compile prompts away using metrics.
- **Context engineering in 2026:** finite windows, progressive disclosure, compaction and caching.
- **Dark arts of skill engineering (Impeccable):** adversarial sub-agents, anti-laziness framing, multi-register rules.
- **The prompt is the platform:** agents replace general frameworks with bespoke code built from specs.
- **The analyst toolkit** (story maps, value propositions) matters more as code gets cheap.
- 9 of 10 talks covered (5 inferred), 1 skipped.

## Key ideas

### 1. Beyond raw strings
Related: [[Agent Skills]].

### 2. Context management
Related: [[Skill Scaling & Task Separation]].

### 3. Optimizers
Reflection and Pareto selection. Related: [[RL & Post-Training]].

### 4. Specs over libraries
Related: [[Durable Agents & Workflows]].

```mermaid
flowchart LR
  SIG[Signature: inputs → outputs] --> MOD[Module: control flow]
  MOD --> AD[Adapter: JSON/XML/BAML]
  AD --> LM[LLM]
  LM --> MET[Metric] --> OPT[Optimizer e.g. GEPA] -->|refined prompts| MOD
```

## Shared themes and disagreements
- **Shared:**
  - Moving beyond raw strings.
  - Context management is first-class.
- **Disagreement: is prompt engineering relevant?** Johnson calls it a legacy workaround; DSPy fans automate and compile it away.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Joining AI" = JoinIn AI, "Dominic Turno" = Dominik Tornow, "Jeepo" = GEPA, "DSPIHub" = a DSPy hub, "Samidi" = Samridhi Vaid, "Guom" = Guillaume (with Paige).

### [Build a Prompt Learning Loop](https://www.youtube.com/watch?v=SbcQYbrvAfI)
- **Speakers:** SallyAnn DeLucia & Fuad Ali, Arize · **Date:** 2026-01-06
- Match inferred (Gemini §8; low confidence).
- Gaps: adaptability, determinism, context.
- Missing tools and poor tool guidance.
- Optimizers: reflection, Pareto selection, prompt merging.
- **Keywords:** optimizers

### [DSPy: The End of Prompt Engineering](https://www.youtube.com/watch?v=-cKUW6n8hBU)
- **Speaker:** Kevin Madura, AlixPartners · **Date:** 2026-01-08
- Match inferred (Gemini §5).
- LLMs as first-class program parts.
- Signatures, modules, adapters.
- Optimizers as a "poor man's deep learning".
- DSPy hub idea.
- **Keywords:** DSPy

### [What Do Models Still Suck At?](https://www.youtube.com/watch?v=R7A8rX-09Zw)
- **Speaker:** Peter Gostev, Arena.ai, BullshitBench · **Date:** 2026-04-24
- Match inferred (Gemini §6; low confidence).
- Prompt subcategories reveal intent and success patterns.
- **Keywords:** prompt classification

### [Prompt to Pipeline: Building with Google's Gen Media Stack](https://www.youtube.com/watch?v=ns9f1fjLD7Y)
- **Speakers:** Paige & Guillaume, Google DeepMind · **Date:** 2026-05-23
- DeepMind generative media: text, image, video, speech.
- 8k/16k limits drove a vector-DB rush.
- Sovereign: run locally or in a private cloud.
- **Keywords:** gen media

### The AI Skill I Rely On Daily ([video](https://www.youtube.com/watch?v=li0SaBt9RDM))
- **Speaker:** Priscila Andre de Oliveira, Sentry · **Date:** 2026-05-27
- Not covered in Gemini's answer (title only).

### [You Can't Prompt the Room: The Last Skill AI Won't Replace](https://www.youtube.com/watch?v=6bmM45jkMDY)
- **Speaker:** Balázs Horváth, VisualLabs · **Date:** 2026-06-28
- Match inferred (Gemini §7; low confidence).
- Code is cheap; the analyst toolkit matters.
- Story mapping, business model canvas.
- Elicit requirements, build the right thing.
- **Keywords:** analyst toolkit

### [The Prompt is the Platform](https://www.youtube.com/watch?v=DqtmZE6Hl0g)
- **Speaker:** Dominik Tornow, Resonate HQ · **Date:** 2026-06-28
- Agents retire general-purpose platforms.
- Bespoke implementations on demand.
- Reuse shifts upstream to specs.
- **Keywords:** bespoke software

### [The Prompt Is Still a Punch Card](https://www.youtube.com/watch?v=hVJOnuhFmTA)
- **Speaker:** Ted Johnson, JoinIn AI · **Date:** 2026-07-02
- Capabilities rise; the interface is unchanged.
- One text straw vs. rich channels.
- Prompt engineering = batch-job packaging.
- Voice mode fails on ambient turns.
- **Keywords:** punch card

### [Context Engineering in 2026](https://www.youtube.com/watch?v=WP3hjUXd918)
- **Speakers:** Louis-François Bouchard, Omar Solano & Samridhi Vaid, Towards AI · **Date:** 2026-08-17
- Full windows degrade quality and cost more.
- Stateless tutors restart from zero.
- Small modular skills, sub-agents.
- Compaction and cache hit rates.
- **Keywords:** context engineering

### [The Dark Arts of Skill Engineering](https://www.youtube.com/watch?v=SQMCtZX3trg)
- **Speaker:** Paul Bakaus, Renaissance Geek (Impeccable) · **Date:** 2026-09-21
- Match inferred (Gemini §2).
- Impeccable as an MoE-like skill.
- Adversarial sub-agent debates.
- Frame skipped steps as a degraded experience.
- Multi-register rules; memory and evals.
- **Keywords:** skill engineering

## Glossary
| Term | Definition |
|---|---|
| Signature | DSPy input/output spec |
| Adapter | Formats LM I/O (JSON, XML, BAML) |
| GEPA | Reflective prompt optimizer |
| Compaction | Summarizing context to save tokens |
| Progressive disclosure | Load detail only when needed |

## Background and context
- DSPy is a framework for programming, rather than prompting, language models, with algorithms for optimizing prompts and weights ([source](https://github.com/stanfordnlp/dspy)).

## References
- Videos linked above (10).
- https://github.com/stanfordnlp/dspy
- Gemini notebook `f9a27a4c-7093-4278-a6a8-5cb6e1493a8e` (Nabat account)
- Index: [[README]]
