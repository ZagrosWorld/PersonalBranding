---
tags: [ai-engineer, evals, llm-as-judge, verifiers, rubrics, meta-evaluation, phoenix, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 47
parent: Evals, Observability & Reliability
videos: 11
notebook: 30bdea48-e515-41ba-a29a-1aece8749ca7
updated: 2026-11-03
---

# LLM-as-Judge & Eval Basics

## TL;DR
- **Evals lie.** LLM judges show position bias, vague criteria give noise, and stats are missing.
- **Judges can be confidently wrong.** A Microsoft/Browserbase case: a 7B web agent scored **74%** under the official WebVoyager GPT-4o judge but only **38%** under a human-aligned universal verifier. Teams risk training "more competent liars".
- **Rubric anatomy** (Arize): judge role, explicit criteria, instructions, input data, output format. Replace "helpful" with checkable rules ("matches requested number of days, keeps totals within budget").
- **Layer it:** cheap deterministic code evals, then LLM judges, then **meta-evaluation** against human labels.
- **Lyft's launch gates:** offline multi-turn simulation with personas, statistical rigor, and clear regression ownership.
- **"Test the job, not just the answer."**
- 3 of 11 talks are uncovered (Schmid, Dhinakaran, Langfuse).

## Key ideas

### 1. Judge reliability is the bottleneck
Weak judge models without rubrics corrupt benchmarks and RL rewards. Related: [[LLM Benchmarking]].

### 2. Specific, multi-part rubrics
Criteria should come from all stakeholders (PM, CS, sales), not just engineers.

### 3. Code evals first, LLM evals second
Code evals are fast, cheap and deterministic, for format and length. LLM evals handle semantic qualities such as faithfulness and tone.

### 4. Gates and flywheels
Offline simulation → launch gate → online tracing → golden set growth. Related: [[Evaluating Shipped Agents]].

### 5. Exams measure bounded questions
Benchmarks (SWE-bench, HLE) are single signals. Design evals around the product's promise.

```mermaid
flowchart TD
  OUT[Agent trace / output] --> CE[Code evals: regex, JSON, length]
  OUT --> J[LLM judge]
  R[Rubric: role · criteria · instructions · input · format] --> J
  J --> PB{Biases? position, weak model}
  PB --> ME[Meta-eval vs human labels]
  CE & ME --> SCORE[Score + confidence interval]
  SCORE --> GATE{Launch gate}
  GATE -->|pass| PROD[Production + online evals]
  GATE -->|fail| FIX[Fix prompt/agent - avoid whack-a-mole]
  PROD --> GS[Golden set / flywheel] --> OUT
```

## Shared themes and disagreements
- **Shared:**
  - Naive evals and benchmarks can't be trusted.
  - Agents cascade errors.
  - Specific rubrics.
  - Humans in the loop.
- **Disagreement: benchmark utility.** Some lean on SWE-bench and OSWorld. Ramakrishnan Lokanathan and Browserbase/Microsoft warn that judges are misaligned and verdicts "confidently wrong".
- **Disagreement: complexity vs. simplicity.** Lyft runs large simulation engines with personas and calibration. Arize advocates starting lean with local tracing, code checks and step-by-step rubrics.

## Per-video notes
> Gemini merged and renamed talks. Matches marked inferred are judged from content. Speakers and dates come from the metadata. Gemini spellings: "Arise" = Arize, "Lori" = Laurie, "Asha" = Akshay Sharma, "Rahak Krishnan" = Ramakrishnan Lokanathan (likely), "FARS 7B" kept as written.

### [Ship Real Agents: Hands-On Evals for Agentic Applications](https://www.youtube.com/watch?v=Xfl50508LZM)
- **Speaker:** Laurie Voss (Arize) · **Date:** 2026-05-14
- Match inferred (Gemini §5, "Practical Frameworks").
- Agents cascade errors across execution paths.
- Five-part judge rubric: role, criteria, instructions, input, format.
- Code evals vs. LLM evals; meta-evaluation.
- Data flywheel with golden sets and non-technical feedback.
- **Keywords:** rubric anatomy, meta-evaluation, flywheel

### [LLM Observability, Evaluation, Experimentation Platform](https://www.youtube.com/watch?v=JsCCrBF7F1g)
- **Speaker:** Dat Ngo (Arize) · **Date:** 2026-06-07
- Match inferred, low confidence (Gemini §8, "The AI Engineering Loop", presenter unnamed).
- Isolate variables: change only the prompt when testing.
- LLM judges for semantics, code evals for exact match and classification.
- Measurement drives iteration.
- **Keywords:** experimentation, variable isolation, engineering loop

### [Don't Ship Skills Without Evals](https://www.youtube.com/watch?v=0vphxNt4wyk)
- **Speaker:** Philipp Schmid (Google DeepMind) · **Date:** 2026-07-14
- Not covered in Gemini's answer (title only).

### [Build Evals That Actually Matter](https://www.youtube.com/watch?v=3z2uT5aDx_Y)
- **Speakers:** Nick Ung & Akshay Sharma (Lyft) · **Date:** 2026-07-19
- Two years of the Ethos multi-agent support system.
- Offline simulation with synthetic, production-representative multi-turn personas.
- Strict launch gates.
- Why evals fail: no gating, noisy generic judges, unclear regression ownership. Fix with confidence intervals, calibration and sampling.
- **Keywords:** Lyft Ethos, launch gates, simulation, statistical rigor

### [The Future of Evals: From LLM as a Judge to Agent as a Judge](https://www.youtube.com/watch?v=q2JrUKBMf0w)
- **Speaker:** Aparna Dhinakaran (Arize AI) · **Date:** 2026-07-24
- Not covered in Gemini's answer (title only).

### [Your LLM Judge Is a Confident Liar: Building Better Verifiers](https://www.youtube.com/watch?v=xLxhT2ZI7UM)
- **Speakers:** Browserbase (Gemini: Miguel, Browserbase, with Corby, Microsoft) · **Date:** 2026-10-05
- The web has no stable ground truth; environment errors and non-determinism.
- OSWorld, Online-Mind2Web and WebVoyager judges are "confidently wrong", which trains better liars.
- A 7B web agent scored 74% under the GPT-4o judge and 38% under a human-aligned universal verifier.
- Weak judges (GPT-4o-mini or GPT-4o) without rubrics fail.
- **Keywords:** verifiers, web agents, WebVoyager, RL environments

### [Evals in AI: A Deep Dive](https://www.youtube.com/watch?v=NdrSPm6NCdk)
- **Speaker:** Tejas Kumar (IBM) · **Date:** 2026-10-05
- Match inferred (Gemini §1, "IBM watsonx Data Team", speaker unnamed).
- LLM-as-a-judge (pairwise or pointwise) is the de facto standard despite non-determinism.
- "Evals lie": position bias.
- Aligning judges with human expectations is hard; go beyond binary pass/fail.
- **Keywords:** LLM-as-judge, position bias, Granite

### [How to Know If Your AI Agent Is Any Good: Evals With Phoenix & Claude](https://www.youtube.com/watch?v=SHMCGrNJJGc)
- **Speaker:** Laurie Voss (Arize AI) · **Date:** 2026-10-17
- Match inferred (Gemini §7 workshop).
- Prompt "whack-a-mole": fixing one issue breaks another.
- Phoenix set up locally with TypeScript/Node for end-to-end traces.
- Eval scores let you compare models when switching providers; custom evaluators (e.g. buy/sell/hold advice).
- **Keywords:** Phoenix, whack-a-mole, Claude Agent SDK

### [Evals for High-Stakes AI Agents](https://www.youtube.com/watch?v=obfPzbapMIM)
- **Speakers:** Doneyli De Jesus & Annabell Schäfer (Langfuse) · **Date:** 2026-10-18
- Not covered in Gemini's answer (title only).

### [How to Write Your First AI Eval](https://www.youtube.com/watch?v=gv4w23xYj-0)
- **Speaker:** SallyAnn DeLucia (Arize AI) · **Date:** 2026-10-25
- Evals are the main signal for improving agents; unit tests miss multi-call traces.
- Recipe: concrete criteria instead of "helpful".
- Lifecycle: instrument → rubric → align with human annotations → online evals.
- All stakeholders define success.
- **Keywords:** first eval, criteria, human alignment

### [If Your AI Scores 100%, Your Eval Is Wrong](https://www.youtube.com/watch?v=7WUzHIF32vA)
- **Speaker:** Ramakrishnan Lokanathan (eslams.com) · **Date:** 2026-11-01
- Match inferred (Gemini §6, "Rahak Krishnan, Cochin").
- Exams (SAT, GMAT, bar) measure bounded questions and are one signal.
- Don't over-index on SWE-bench or HLE.
- "Test the job, not just the answer"; continuous human review and customer feedback.
- **Keywords:** first-principles evals, product promise

## Glossary
| Term | Definition |
|---|---|
| LLM-as-a-judge | A model grades outputs by rubric (pointwise or pairwise) |
| Position bias | A judge favoring an option because of its order |
| Verifier | Component deciding task success, used for evals or RL rewards |
| Rubric | Structured criteria and output format for a judge |
| Meta-evaluation | Checking judges against human ground truth |
| Launch gate | Offline threshold required before shipping |
| Data flywheel | Feedback loop growing golden sets and quality |

## Background and context
- **Judge biases:** Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (arXiv 2306.05685), examines "position, verbosity, and self-enhancement biases" of LLM judges and verifies judge-human agreement with MT-bench and Chatbot Arena ([arXiv](https://arxiv.org/abs/2306.05685)).

## References
- Videos linked above (11).
- https://arxiv.org/abs/2306.05685
- Gemini notebook `30bdea48-e515-41ba-a29a-1aece8749ca7` (Nabat account)
- Index: [[README]]
