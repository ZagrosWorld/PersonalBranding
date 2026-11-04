---
tags: [product-engineering, llm-gateways, healthcare-ai, quantization, enterprise, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 78
parent: Product, Leadership & Careers
videos: 9
notebook: fb7ba0a4-7b5b-43e1-b565-62e4ebd72a69
updated: 2026-11-04
---

# Product Engineering & Enterprise Sales

## TL;DR
- **Adaptive engineering:** fixed harnesses are brittle in messy multi-agent worlds. Engineers design rules of play and govern emergent harnesses.
- **Build the right thing:** jobs to be done, the Kano model, The Mom Test, and no "user error".
- **Abridge:** ambient documentation as a wedge into clinical decision support. Physician adjudication plus LLM judges; decomposed post-trained small models.
- **LLM gateways (Twilio):** smart cross-provider fallback rather than blind retries, normalization layers, per-route keys, bounded queues with load shedding.
- **The hidden cost of speed (MiniMax):** 4-bit KV and MoE quantization plus speculative decoding. Test the whole job.
- **The boring 60%** of enterprise AI is data, integration and change management. AI is a flashlight on tech debt.
- 7 of 9 talks covered (3 inferred), 2 skipped.

## Key ideas

### 1. Emergent harnesses
Related: [[Harness Engineering & Agent Surfaces]].

### 2. Product sense
Related: [[AI Product Design & Production]].

### 3. Gateways
Related: [[MCP Registries, Gateways & Future]].

### 4. Speed vs. fidelity
Related: [[Inference Engines & KV Cache]].

```mermaid
flowchart LR
  APP[App] --> GW[LLM gateway: auth, rate limits, normalization]
  GW -->|primary| P1[Provider A]
  GW -->|smart fallback| P2[Provider B]
  GW --> Q[Bounded queue + load shedding]
  P1 --> EV[Whole-job eval: sources, math]
```

## Shared themes and disagreements
- **Shared:**
  - Quality vs. cost and latency.
  - Moving beyond monoliths.
  - Real-world impact over demos.
- **Disagreement: central vs. decentralized gateways.** One gateway vs. decentralized traffic with central governance.
- **Disagreement: guardrails vs. emergence.** Fixed policies vs. self-organizing harnesses.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Rajie/Aniche Labs" = Rajiv Chandegra/Annicha Labs, "Michael" = Gemini's name for the product-engineering speaker (metadata: Kent C. Dodds), "ABridge" = Abridge, "Kanesh" = Kanish Manuja, "M3.1 Flash" (as transcribed).

### [Beyond the Harness: A Journey Towards Adaptative Engineering](https://www.youtube.com/watch?v=qdZzND79mcg)
- **Speaker:** Rajiv Chandegra, Annicha Labs · **Date:** 2026-07-07
- Fixed harnesses work in software sandboxes.
- They become brittle in dynamic multi-agent worlds.
- Design constraints; harnesses emerge and dissolve at runtime.
- A continuum of control: freedom vs. guardrails.
- **Keywords:** adaptive engineering

### [From Ambient Documentation to Clinical Intelligence](https://www.youtube.com/watch?v=u6q-byPWUuo)
- **Speaker:** Chaitanya Asawa, Abridge · **Date:** 2026-08-19
- "Pajama time" SOAP notes cause burnout.
- Ambient documentation as the wedge.
- Clinical decision support via EHR plus dialogue plus guidelines.
- Physician adjudication, LLM judges, decomposed small models.
- **Keywords:** ambient documentation, CDS

### [Productionizing LLM Gateways: Architecture, Tradeoffs and Hard Lessons](https://www.youtube.com/watch?v=zrZ1amZBSPw)
- **Speaker:** Kanish Manuja, Twilio · **Date:** 2026-08-28
- Gateway as routing/auth/governance middleware.
- Blind retries ruin latency and cost.
- Normalize schemas, tools, limits, stop reasons.
- Per-route keys, bounded queues, load shedding; avoid a single point of failure.
- **Keywords:** LLM gateway, fallback

### [Which AI startups actually land enterprise contracts?](https://www.youtube.com/watch?v=7A65O-0lvKE)
- **Speaker:** Brian Lewis, Millennium · **Date:** 2026-08-29
- Match inferred (Gemini §6; low confidence).
- The boring 60%: data, architecture, enablement, change.
- AI as a flashlight on debt.
- Entitlements, governance and audit logs first.
- **Keywords:** enterprise readiness

### The End of the Static Screen: Architecting Intent-Driven UX ([video](https://www.youtube.com/watch?v=QrMcNe2jjt8))
- **Speaker:** Gus Iwanaga, commercetools · **Date:** 2026-09-01
- Not covered in Gemini's answer (title only).

### Homa: The End of TCP for AI Clusters ([video](https://www.youtube.com/watch?v=eZ8WWZzoaR0))
- **Speaker:** John Ousterhout, Stanford · **Date:** 2026-09-17
- Not covered in Gemini's answer (title only).

### [Build the Right Thing: Product Engineering (Part 2)](https://www.youtube.com/watch?v=s0hFne6EeOI)
- **Speaker:** Kent C. Dodds, EpicProduct.engineer · **Date:** 2026-10-05
- Match inferred (Gemini §2; low confidence).
- Gemini gives one section for both parts.
- Systems thinking; no "user error" (Don Norman).
- The Mom Test and early prototypes.
- **Keywords:** Mom Test

### [Build the Right Thing: Product Engineering (Part 1)](https://www.youtube.com/watch?v=_fHTqOs5wQA)
- **Speaker:** Kent C. Dodds, EpicProduct.engineer · **Date:** 2026-10-05
- Match inferred (Gemini §2).
- Building the right thing is the durable skill.
- Jobs to be done: functional, social, emotional.
- Kano model: basic, performance, excitement, reverse.
- **Keywords:** JTBD, Kano

### [Is a Faster Model Actually Faster? Test the Whole Job](https://www.youtube.com/watch?v=YvQ4BVTWfHI)
- **Speaker:** Morgan Suo, MiniMax · **Date:** 2026-10-21
- Speed means little if sources or math are missed.
- KV cache from 8-bit to 4-bit, queries kept at 8-bit.
- 4-bit MoE experts; shared experts intact.
- Speculative decoding plus validation.
- **Keywords:** KV quantization, speculative decoding

## Glossary
| Term | Definition |
|---|---|
| Adaptive engineering | Designing rules for emergent harnesses |
| Kano model | Feature categorization by satisfaction |
| CDS | Clinical decision support |
| Load shedding | Dropping excess requests under load |
| Speculative decoding | Draft-then-verify generation |

## Background and context
- The Kano model is a product-development and customer-satisfaction theory developed in the 1980s by Noriaki Kano, classifying preferences into five categories ([source](https://en.wikipedia.org/wiki/Kano_model)).

## References
- Videos linked above (9).
- https://en.wikipedia.org/wiki/Kano_model
- Gemini notebook `fb7ba0a4-7b5b-43e1-b565-62e4ebd72a69` (Nabat account)
- Index: [[README]]
