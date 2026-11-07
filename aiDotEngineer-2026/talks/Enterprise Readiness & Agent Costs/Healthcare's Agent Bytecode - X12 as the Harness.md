---
title: "Healthcare’s Agent Bytecode: X12 as the Harness for AI Agents"
speaker: [Vasant Kearney]
company: Onlay
date: 2026-08-19
url: https://www.youtube.com/watch?v=UyyOoJmuATU
batch: "Enterprise Readiness & Agent Costs"
format: talk (~20 min)
tags: [healthcare-claims, x12, structured-harness, guardrails, memory-bias, multimodal, insurance, agentic-execution-layer]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Healthcare's Agent Bytecode: X12 as the Harness — Vasant Kearney (Onlay)

The speaker doesn't state his name in the transcript; the name and company are from the metadata title.

Coverage (audit 2026-11-07): all 490 caption segments, 0:01–20:24, read end to end from the saved JSON.

## TL;DR
- Goal framing: healthcare agents must **reduce cost** (here, the cost of dealing with insurance) or **improve patient experience**, not just be exciting technology.
- Analogy: solving handwritten digits doesn't let you deposit a cheque; the surrounding pieces are the harness. A claim journey (eligibility → treatment → documents → claim → payment) is many small AI steps.
- **X12 as harness:** LLMs do well when "confined", with clear, limited values to predict. Every insurer interaction (phone, portal, desktop) can be reduced to an X12 transaction (270 eligibility, 275 attachments, 999 acknowledgement, 835 payment/EOB). It's a public, standard schema, so agents and new engineers already know it.
- Strict structure gives errors in a 50-step chain "something grounded that can be rejected" against. Balance free agentic reasoning against hard-coding, which leads to bloat and big teams.
- **Memory** is kept in a database at partner, organization and user level (not local files). Persistent memory also adds **bias**, so users must be able to break out of yesterday's pattern.
- No ground truth from payers: phone, portal and X12 can all agree and still be wrong. Treat the internal X12 as "semi-correct ... until downstream evidence proves it otherwise".
- New models aren't automatically better for *your* system; redo evals, tests and validation before swapping. Be "AI pilled" and "AI skeptical".

## The problem
In a long multimodal chain, "each step is an opportunity to introduce an error", which is costly and slow ([10:27](https://youtu.be/UyyOoJmuATU?t=627)). Reducing images to findings for cheaper downstream models can drop context a later procedure needs ([5:12](https://youtu.be/UyyOoJmuATU?t=312)).

## Solution architecture
```mermaid
flowchart LR
  ACT[Agent actions<br/>phone call, web portal, desktop/PMS,<br/>EHR, DB/code queries] --> NORM[Normalize to internal X12<br/>semi-correct until disproved]
  NORM --> TX[270 eligibility → 275 attachments →<br/>837-style claim → 999 ack → status → 835 EOB]
  TX --> GR{Schema guardrail<br/>reject invalid step}
  GR -->|ok| NEXT[Next step]
  GR -->|reject| ACT
  MEM[(DB memory: partner / org / user<br/>with escape hatch for bias)] --> ACT
  EV[Evals redone per model swap] -.-> ACT
```
(The 837 claim code is our inference; the talk names 270, 275, 999 and 835.)

## Additional source detail (audit)
- **Speaker identity**: the captions never state the speaker's name or company. The frontmatter comes from the video metadata.
- **Audience poll** ([0:01](https://youtu.be/UyyOoJmuATU?t=1)–[0:55](https://youtu.be/UyyOoJmuATU?t=55)): many people were on the healthcare side, many built agentic workflows (a big overlap), and almost everyone had "models running right now".
- **History recap** ([2:01](https://youtu.be/UyyOoJmuATU?t=121)–[3:00](https://youtu.be/UyyOoJmuATU?t=180)): CNNs and large-scale unsupervised learning (2011–12), then "Attention is all you need", then chat LLMs, then execution-layer agents (Claude Code, Codex, OpenClaw, Hermes agent, and "our system internally").
- **Desktop use** ([5:50](https://youtu.be/UyyOoJmuATU?t=350)–[6:10](https://youtu.be/UyyOoJmuATU?t=370)): practice-software buttons and shapes are sometimes only obvious multimodally.
- **Write implications** ([7:00](https://youtu.be/UyyOoJmuATU?t=420)–[7:10](https://youtu.be/UyyOoJmuATU?t=430)): actions in PMSs or on the desktop have write effects. At minimum you get user logs.
- **Why X12 suits LLMs** ([9:00](https://youtu.be/UyyOoJmuATU?t=540)–[9:20](https://youtu.be/UyyOoJmuATU?t=560)): like strict formats ("COBOL" or "typescript"), it gives the model "clear limited values" to predict.
- **User memory example** ([11:30](https://youtu.be/UyyOoJmuATU?t=690)–[11:55](https://youtu.be/UyyOoJmuATU?t=715)): staff at multi-site health organizations repeat the same work daily. A few words like "eligibility" in a known context let the agent infer intent, which is also the source of bias.
- **Why payer data conflicts** ([15:30](https://youtu.be/UyyOoJmuATU?t=930)–[16:00](https://youtu.be/UyyOoJmuATU?t=960)): a payer's web portal, phone system, X12 layer or FHIR interface may each be built by different teams or contracted companies. Example: all three channels say "covered", then the claim is denied for no coverage. Over time you learn which channel is more reliable for each payer. "any time can be wrong... So, have fun."
- **Claim as invoice** ([18:00](https://youtu.be/UyyOoJmuATU?t=1080)–[18:20](https://youtu.be/UyyOoJmuATU?t=1100)): the claim is a sealed receipt of the work done, and then "the ball is in insurance company's court". CBCT image slices can serve as the requested evidence.
- **Skepticism rationale** ([19:05](https://youtu.be/UyyOoJmuATU?t=1145)–[19:20](https://youtu.be/UyyOoJmuATU?t=1160)): "we make mistakes designing them. We might set them up to fail."
- **Close**: no Q&A.

## Numbers
- A claim task "might be that you have like 50 steps" (illustrative, [9:21](https://youtu.be/UyyOoJmuATU?t=561)). Routine tasks run "a thousand times a day" (illustrative). No measured results.

## What failed / tried first
- Swapping in a "better" model without re-validation.
- Reducing multimodal inputs to findings too early.
- Fully hard-coded workflows "can explode to be just unmanageable" ([10:27](https://youtu.be/UyyOoJmuATU?t=627)).

## Lessons
- Use an existing industry standard as the agent's contract instead of inventing a schema ("If you ask agents to make a schema for you you're going to get like all sorts of stuff").
- Put memory where it can be audited and logically separated.
- Model the reliability of each data source per payer over time.
- Use small, cheap models for high-volume routine steps.

## Quotes
- "being AI filled is great, but you should also be very AI skeptical" ([19:00](https://youtu.be/UyyOoJmuATU?t=1140)), as captioned ("AI pilled")
- "you can't just replace the model and assume it's going to be better it's different" ([7:48](https://youtu.be/UyyOoJmuATU?t=468))
- "as you introduce memory, you also persistent memory across chats, across days, you also introduce bias" ([12:01](https://youtu.be/UyyOoJmuATU?t=721))

## Tools and companies
X12 (EDI healthcare transactions), FHIR ("fire" in captions), EHR/PMS systems, Claude Code, Codex, OpenClaw, Hermes agent, ACH, CBCT imaging.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** a standard schema as guardrail is a strong, cheap pattern. It matches the HTML-native argument in [[Harness Engineering & Agent Surfaces]]: use formats the model already knows.
- **Software factory:** for our notes, the fixed schema plus verify_deep is our own "X12".
- **Personal brand:** bytecode for an industry protocol is a good metaphor for vertical AI posts.
- **Founder:** if the survival app touches medical info, ground it in existing standards (FHIR or X12) rather than custom JSON.

## Key concepts
[[X12 harness]] · [[Structured guardrails]] · [[Memory bias]] · [[Semi-correct ground truth]] · [[Agentic execution layer]]

## Open questions
- How does Onlay score payer-source reliability? (mentioned, not detailed)

## References
- Talk: https://www.youtube.com/watch?v=UyyOoJmuATU
