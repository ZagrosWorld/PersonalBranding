---
tags: [ai-engineer, agents, context-engineering, long-context, embodied-ai, privacy, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 04
parent: Agents in Production
videos: 11
notebook: e2c771bf-9965-426e-b060-c71512cd7623
updated: 2026-11-07
---

# Agent Context Limits & Speed

## TL;DR
- More context doesn't make agents better. Relevant, relational context does. Raw MCP or RAG dumps plateau, and agents stop at the first plausible answer.
- A context engine cut tokens from about 21M to about 10.8M on the same task (speaker figure).
- Multi-agent splits (about 80% exploratory reasoning, 20% deterministic validation) with loop counters and critic nodes keep runs fast and bounded.
- The frontier is moving to long-context open models (1M tokens) and to embodied and physical agents.
- Secrets leak through agents unless you use TEEs, split-key custody and anonymization.

## Talk notes
> 11 talks · all 11 transcripts fetched; each talk has a deep note in `talks/Agent Context Limits & Speed/`.

| Talk | Speaker | Note |
|---|---|---|
| Stop babysitting your agents... | Brandon Waselnuk, Unblocked | [[Stop Babysitting Your Agents - Context Engines]] |
| Why More Context Makes Your Agent Dumber and What to Do About It | Nupur Sharma, Qodo | [[Why More Context Makes Your Agent Dumber]] |
| SimulationMaxxing: How we ship agents 20× faster | Aman Gupta (Nubank) + Shreya Rajpal (Snowglobe) | [[SimulationMaxxing - How Nubank Ships Agents 20x Faster]] |
| Why AI Agents Need Million-Token Context | Thomas Wolf & Olive Song, MiniMax | [[Why AI Agents Need Million-Token Context - MiniMax M3]] |
| Your agents lack context: Here's how to fix "You're absolutely right!" | Brandon Waselnuk, Unblocked | [[Your Agents Lack Context - Fixing You're Absolutely Right]] |
| From VLM/VLA's to Embodied Agents | Armen Aghajanyan, Perceptron AI | [[From VLMs and VLAs to Embodied Agents]] |
| I Gave an AI a Body | Cyrus Clarke, MIT Media Lab | [[I Gave an AI a Body]] |
| How Secrets Leak Through AI Agents (and How to Stop It) | Joshua Mo, Venice AI | [[How Secrets Leak Through AI Agents]] |
| Stop Telling Agents How | OpenProse team (Dan, Raymond, Jose) | [[Stop Telling Agents How - OpenProse]] |
| Your AI Agent Wants Your Data. Here's How to Lock It Down | Jeff Smith, Oracle | [[Your AI Agent Wants Your Data - Lock It Down]] |
| Why We Rebuilt Microsoft Office From Scratch for AI Agents | Yijia Liang, Compound AI | [[Why We Rebuilt Microsoft Office From Scratch for AI Agents]] |

## Key ideas
1. **Context engines over raw retrieval.** Synthesize relationships across code, Slack and tickets instead of dumping chunks. Related: [[Agent Context Management & Simulation]], [[Context Graphs & Structured Retrieval]], [[Is RAG Dead? Retrieval Basics]].
2. **Bounded multi-agent loops.** Use deterministic gates, loop counters and critic nodes. Related: [[Multi-Agent Architectures]], [[Parallel & Long-Running Agents]].
3. **Long-context open models.** Related: [[Open Models & Language Choice]].
4. **Embodied and physical agents.** Related: [[Agent Design Pitfalls & Perception]], [[Small & On-Device Models]].
5. **Locking down data.** Related: [[Agentic & Code Security]], [[Guardrails & Compliance]].

```mermaid
flowchart LR
  S[Code / Slack / Tickets] --> CE[Context engine: relational synthesis]
  CE -->|focused context| A[Explorer agents ~80%]
  A --> G[Deterministic validator ~20%]
  G -->|fail, loop counter < N| A
  G --> C[Critic node] --> OUT[PR / answer]
  A -.secrets.-> TEE[TEE + split-key custody]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini's speaker names were unreliable. Two notebook sections couldn't be matched to a video with confidence; they are listed at the end.

### [Stop babysitting your agents...](https://www.youtube.com/watch?v=BiG2ssibKGc)
- **Speaker:** Brandon Waselnuk (Unblocked) · **Date:** 2026-05-26
- Gemini merged this talk with the 2026-09-09 follow-up into one section (it names "AJ & Brandon"). The follow-up is the next subsection. The token figure that was listed here belongs to that follow-up.
- MCP-only context plateaus. "Satisfaction of search" bias makes agents stop at the first plausible hit.
- **Keywords:** context engine, satisfaction of search, relational context

### [Your agents lack context: Here's how to fix "You're absolutely right!"](https://www.youtube.com/watch?v=KcVkq5L-0f0)
- **Speaker:** Brandon Waselnuk (Unblocked) · **Date:** 2026-09-09
- Later, tighter version of the May Unblocked talk, with measured numbers and three open-source tools. Full note: [[Your Agents Lack Context - Fixing You're Absolutely Right]].
- Two local maxima: curated context repos rot, and MCP tools can go uncalled (satisfaction of search). Relational questions need schema discovery plus deterministic queries, not RAG alone.
- Speaker claim on one task, same prompt and model: "about 21 million tokens without" vs "10.8 million tokens with it". A wall-clock saving was shown on a slide; the transcript only says "And then 2 hours", which is ambiguous. Typical outcomes claimed: "50% fewer tokens, faster triage". The 21M → 10.8M figure is the vendor's own comparison on one task.
- **Keywords:** context engine, curated context trap, MCP plateau, relational context

### [Why More Context Makes Your Agent Dumber and What to Do About It](https://www.youtube.com/watch?v=EcqMYoIV57A)
- **Speaker:** Nupur Sharma (Qodo) · **Date:** 2026-06-08
- Not covered in the notebook answer. See the Context Rot background below for the general phenomenon.

### [SimulationMaxxing: How we ship agents 20× faster](https://www.youtube.com/watch?v=KMR_RBoCa4M)
- **Speakers:** Aman Gupta (Nubank) + Shreya Rajpal (Snowglobe) · **Date:** 2026-07-29
- Not covered in the notebook answer.

### [Why AI Agents Need Million-Token Context](https://www.youtube.com/watch?v=5Cxe5dv2Xlw)
- **Speakers:** Thomas Wolf & Olive Song (MiniMax) · **Date:** 2026-09-04
- Open-weight models with about 1M-token context for long agentic tasks.
- **Keywords:** open models, long context

### [From VLM/VLA's to Embodied Agents](https://www.youtube.com/watch?v=ZZcE0HeO-Hc)
- **Speaker:** Armen Aghajanyan (Perceptron AI) · **Date:** 2026-09-23
- Matched by inference. Covers embodied models, data-sparse mixture-of-experts, and agentic computer vision.
- **Keywords:** VLA, embodied AI, MoE

### [I Gave an AI a Body](https://www.youtube.com/watch?v=jgWY66RaSrQ)
- **Speaker:** Cyrus Clarke (MIT Media Lab) · **Date:** 2026-09-24
- Physical AI and "aisthesis": an agent's perception through a body and sensors.
- **Keywords:** physical AI, sensing

### [How Secrets Leak Through AI Agents (and How to Stop It)](https://www.youtube.com/watch?v=xn8EsW0wxyc)
- **Speaker:** Venice AI (no individual named in metadata) · **Date:** 2026-10-11
- Matched by inference. Covers TEEs, and split-key custody for encrypting sensitive payloads such as video generation, so a compromised account can't leak data. Also anonymization.
- **Keywords:** TEE, split-key custody, anonymization

### [Stop Telling Agents How](https://www.youtube.com/watch?v=7T-gldvgfpo)
- **Speaker:** not in metadata · **Date:** 2026-10-18
- Possibly one of the unmatched sections below; not confirmed.

### [Your AI Agent Wants Your Data. Here's How to Lock It Down](https://www.youtube.com/watch?v=LnQce-eHm8k)
- **Speaker:** Jeff Smith (Oracle) · **Date:** 2026-10-31
- Not clearly covered. Gemini lists a "Jeff" among the people, and some of the data-lockdown material may come from this talk.

### [Why We Rebuilt Microsoft Office From Scratch for AI Agents](https://www.youtube.com/watch?v=v0UkV5qS9E4)
- **Speaker:** Yijia Liang (Compound AI) · **Date:** 2026-11-01
- Not covered in the notebook answer.

### Notebook sections not matched to a video
- **80/20 multi-agent split:** high-reasoning models handle about 80% open-ended exploration, cheaper deterministic models handle about 20% validation and summarization, with loop counters and a critic node.
- **Event-driven multi-agent workflows in Markdown, with adversarial PR review:** Gemini credits "Jose, Raymond, Dan", who aren't in any batch 04 metadata.

## Shared themes and disagreements
- **Shared:** context quality beats quantity, and loops should be bounded.
- **Tension:** "give agents 1M tokens" (MiniMax) vs. "more context makes agents dumber" (Qodo, Unblocked).

## Glossary
| Term | Definition |
|---|---|
| Satisfaction of search | Stopping at the first plausible answer |
| Context engine | A system that synthesizes relevant, relational context for agents |
| Context rot | Performance degrading as input length grows |
| Critic node | An agent step that reviews other agents' output |
| TEE | Trusted Execution Environment, i.e. hardware-isolated compute |
| Split-key custody | Encryption where no single party holds the full key |

## Background and context
- Chroma's "Context Rot" study (2025-07-14) tested 18 LLMs and found that performance grows less reliable as input length increases, even on simple tasks, and that distractors have non-uniform effects ([Chroma Research](https://research.trychroma.com/context-rot)).
- On LongMemEval, models did much better with focused prompts (about 300 tokens) than with full prompts (about 113k tokens). The authors conclude that what goes into context, and how, matters: "context engineering" ([Chroma Research](https://research.trychroma.com/context-rot)).

## References
- Videos: [BiG2ssibKGc](https://www.youtube.com/watch?v=BiG2ssibKGc) · [EcqMYoIV57A](https://www.youtube.com/watch?v=EcqMYoIV57A) · [KMR_RBoCa4M](https://www.youtube.com/watch?v=KMR_RBoCa4M) · [5Cxe5dv2Xlw](https://www.youtube.com/watch?v=5Cxe5dv2Xlw) · [KcVkq5L-0f0](https://www.youtube.com/watch?v=KcVkq5L-0f0) · [ZZcE0HeO-Hc](https://www.youtube.com/watch?v=ZZcE0HeO-Hc) · [jgWY66RaSrQ](https://www.youtube.com/watch?v=jgWY66RaSrQ) · [xn8EsW0wxyc](https://www.youtube.com/watch?v=xn8EsW0wxyc) · [7T-gldvgfpo](https://www.youtube.com/watch?v=7T-gldvgfpo) · [LnQce-eHm8k](https://www.youtube.com/watch?v=LnQce-eHm8k) · [v0UkV5qS9E4](https://www.youtube.com/watch?v=v0UkV5qS9E4)
- https://research.trychroma.com/context-rot
- Gemini notebook `e2c771bf-9965-426e-b060-c71512cd7623`
- Index: [[README]]
