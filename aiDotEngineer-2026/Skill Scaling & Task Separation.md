---
tags: [skills, judgment, token-efficiency, company-brain, verification, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 84
parent: Context Engineering & Prompting
videos: 9
notebook: 8be7570d-97cd-4ad1-9b75-b25ac7c6c426
updated: 2026-11-04
---

# Skill Scaling & Task Separation

## TL;DR
- **Judgment, not intelligence, is the bottleneck** (Reddit). Codify taste into skills, make gates legible, climb a verification ladder, and fold post-mortems back in.
- **Separate the task from the model:** functions, specs, code and evals (DSPy community).
- **Token maxing is a cost, not a score.** A prod-vs-prod ceiling test (~93% agreement), then prefix caching, trimming and right-sizing.
- **Skills as enterprise knowledge** need a catalog and governance (QuantumBlack).
- **Company brains leak.** Use markdown plus access control, and grow it rather than building it (PromptQL).
- **Teacher–doer loops** for browser agents: 4–7× savings.
- 7 of 9 talks covered (2 inferred), 2 skipped.

## Key ideas

### 1. Codified judgment
Related: [[Agent Skills]].

### 2. Token efficiency
Related: [[Inference Engines & KV Cache]].

### 3. Governance
Related: [[Guardrails & Compliance]].

### 4. Learning loops
Related: [[Prompt Engineering & DSPy]].

```mermaid
flowchart LR
  D[Doer agent: browser actions] -->|traces| T[Teacher agent: diagnose]
  T -->|tactics| SK[Persistent skills]
  SK --> D
  V[Verification ladder: build, tests, screenshots] --> H[Human review]
```

## Shared themes and disagreements
- **Shared:**
  - Model intelligence alone isn't enough.
  - Codify knowledge.
  - Closed-loop verification.
- **Disagreement: top-down vs. grown governance.** Central RBAC vs. organic contribution (Gopal).
- **Disagreement: autonomy vs. human verification.** Self-healing loops vs. mandatory review in banking.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Andrew Robbittor/Robbitor" = Andrew Orobator, "Maxim Rest" = Maxime Rivest, "DSPI" = DSPy, "Alvin" = Alvin Pane, "Imatel / Quantum Black" = Imad Touil / QuantumBlack, "Hasura" (Gemini; metadata: PromptQL).

### How I deleted 95% of my agent skills and got better results ([video](https://www.youtube.com/watch?v=vy7o1g2iHY8))
- **Speaker:** Nick Nisi, WorkOS · **Date:** 2026-05-30
- Not covered in Gemini's answer (title only).

### [The Unreasonable Effectiveness of Separating the Task from the Model](https://www.youtube.com/watch?v=GgLQ02aO-hs)
- **Speakers:** Maxime Rivest & Isaac Miller · **Date:** 2026-07-23
- Reusable, testable functions for AI programs.
- Last-mile learning of business context.
- Unify specs, code, evals.
- Measure against business metrics.
- **Keywords:** task separation

### [AI-Native Organisations Run on Skills: How to Structure and Scale Them](https://www.youtube.com/watch?v=M05vON8i0aI)
- **Speaker:** Imad Touil, QuantumBlack · **Date:** 2026-08-28
- Two-loop agentic stack.
- Skills as executable know-how.
- Backstage-like catalog.
- GDPR and retention; governed auto-evolution.
- **Keywords:** skills governance

### [Your company brain will leak secrets: how we stopped it for big banks](https://www.youtube.com/watch?v=0uC6u0lJJl4)
- **Speaker:** Tanmai Gopal, PromptQL · **Date:** 2026-09-03
- Company brains leak (e.g. compensation).
- Three enterprise tolerance tiers.
- Markdown plus access control.
- Grow, don't build; avoid silos.
- **Keywords:** company brain

### 500 Skills, Zero Fine-Tuning: LinkedIn's Playbook for AI Agents ([video](https://www.youtube.com/watch?v=9wZpvF3QleU))
- **Speaker:** Ajay Prakash, LinkedIn · **Date:** 2026-09-09
- Not covered in Gemini's answer (title only).

### [Scale the Judgment, Not the Model](https://www.youtube.com/watch?v=6MudaeKdBSk)
- **Speaker:** Andrew Orobator, Reddit · **Date:** 2026-09-27
- Org provides judgment; model provides talent.
- Codify taste into skills and personas.
- Legible gates; verification ladder.
- Agents lie without proof; post-mortems prevent skill rot (§7).
- **Keywords:** judgment, verification

### [Stop Prompting](https://www.youtube.com/watch?v=E3KbFLAGD6A)
- **Speaker:** Greg Pstrucha, Sentry · **Date:** 2026-10-09
- Match inferred (Gemini §9; low confidence).
- Linters can't catch qualitative design bloat.
- Proxy metrics become snake oil.
- Taste or agent peer review.
- **Keywords:** linter limits

### [Hill-Climbing Skills: Improve Agents Without Changing the Model](https://www.youtube.com/watch?v=p7gaxmCUiIU)
- **Speaker:** Shubhankar Srivastava, Browserbase · **Date:** 2026-10-11
- Match inferred (Gemini §8).
- Cold start on long web tasks.
- Teacher–doer architecture.
- Tactics saved as skills.
- 4–7× savings; avoid overcorrection.
- **Keywords:** teacher-doer

### [How to Actually Tokenmaxx and Save Millions](https://www.youtube.com/watch?v=8g1N_a3h9H0)
- **Speaker:** Alvin Pane, OutRival · **Date:** 2026-10-14
- Tokens are a cost.
- Bloat tax from defensive prompts.
- Ceiling test: ~93% prod agreement.
- Caching → trimming → right-sizing; per-category bounds.
- **Keywords:** tokenmaxx

## Glossary
| Term | Definition |
|---|---|
| Verification ladder | Escalating checks before merge |
| Company brain | Shared markdown context plus ACLs |
| Ceiling test | A/B of a model against itself |
| Teacher–doer | One agent acts, another learns from traces |
| Skill rot | Skills going stale as code changes |

## Background and context
- DSPy (Declarative Self-improving Python) replaces brittle prompts with compositional modules and optimizes prompts and weights ([source](https://github.com/stanfordnlp/dspy)).

## References
- Videos linked above (9).
- https://github.com/stanfordnlp/dspy
- Gemini notebook `8be7570d-97cd-4ad1-9b75-b25ac7c6c426` (Nabat account)
- Index: [[README]]
