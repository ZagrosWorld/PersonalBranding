---
title: "Tribal Dungeons of Global Shipping: AI Agents at Global Scale"
speaker: [Dmitry Buykin]
company: Maersk
date: 2026-08-29
url: https://www.youtube.com/watch?v=dQ-_i1tZiws
batch: "GTM & Event-Driven Agents"
format: practitioner talk (~12 min)
tags: [sops, exception-handling, logistics, harness, corrections, heatmaps, composite-tools, no-mcp, production-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# Tribal Dungeons of Global Shipping — Dmitry Buykin (Maersk)

Coverage (audit 2026-11-07): all 224 caption segments, 0:01–12:02, read end to end from the saved JSON.

## TL;DR
- Every shipment is "an orchestration of many parallel state machines". The happy path is already automated; the expensive part is the long tail of exceptions.
- "Tribal dungeons": the knowledge exists but isn't in a form an agent can execute. Legacy SOPs are sequences of screenshots. Agent SOPs need preconditions, decisions, identifiers, back-end calls, validation, recovery and evidence.
- The architecture has three parts: an SOP corpus (process memory, about 20× the runtime), an execution runtime, and expert feedback capture. "The refining loop around the agent is the system."
- Quality came from more than 100,000 corrections over 9 months, replayed on real cases with writes disabled. It didn't come from a bigger model.
- The five-move blueprint: representable, bounded, observable, cheap correction, compounding improvement. They use no MCP; tools are distilled and exposed through function calling.

## The problem
Exceptions need "expert orchestration across uh multiple incomplete systems" ([1:33](https://youtu.be/dQ-_i1tZiws?t=93)). The gap: "Stable intent detection tool calls you can guarantee are safe integrating with legacy back ends and results evaluated with experts" ([2:04](https://youtu.be/dQ-_i1tZiws?t=124)). Each country describes the same process differently.

## Solution architecture
```mermaid
flowchart LR
  E[Experts own the what] --> SOP[SOP corpus<br/>per-country variants, ~20x runtime]
  SOP --> RT[Execution runtime<br/>200+ concurrent instances]
  RT --> TR[Traces = shared evidence]
  TR --> TB[Triage bench<br/>clusters failures, heatmaps]
  TB --> C[Correction -> executable change]
  C --> RP[Replay real cases, writes disabled]
  RP --> SOP
  RT --> H[Harness cage<br/>classifier eval, write gate, review]
  RP --> CT[Composite tools from proven step sequences<br/>rolled out across countries]
```
- Failure mapping: "if we have wrong workflow then classifier eval. If it's wrong right then right gate. If it's wrong assumption then it's a mere view" ([8:25](https://youtu.be/dQ-_i1tZiws?t=505); we read "right" as write and "mere view" as review).
- "A correction only counts when it becomes an executable change" ([5:15](https://youtu.be/dQ-_i1tZiws?t=315)).
- Composite tools: they merge repeatable successful sequences into bigger tools that other agents reuse, then roll them out "for hundreds country in one go" ([10:00](https://youtu.be/dQ-_i1tZiws?t=600)).

## Additional source detail (audit)
- **Framing** ([0:01](https://youtu.be/dQ-_i1tZiws?t=1)–[1:30](https://youtu.be/dQ-_i1tZiws?t=90)): a "practitioner report" from production. He skips the generic agent-loop intro. A joke slide contrasts AI-builder laptop dreams with operations "outside of AI bubble in San Francisco".
- **Country variation** ([3:45](https://youtu.be/dQ-_i1tZiws?t=225)–[4:20](https://youtu.be/dQ-_i1tZiws?t=260)): after an SAP slide mix-up, he showed the UK version as an example of how the same process is described differently per country. The SOP corpus is the company's process memory, adapted to each country's conditions.
- **Why latency is minutes** ([4:41](https://youtu.be/dQ-_i1tZiws?t=281)–[5:10](https://youtu.be/dQ-_i1tZiws?t=310)): legacy back ends, not the agent loop, set the floor.
- **Effort chart** ([6:13](https://youtu.be/dQ-_i1tZiws?t=373)–[7:10](https://youtu.be/dQ-_i1tZiws?t=430)): vibe coding plateaus first, then spec-driven development, and then, as he puts it, the real work starts. It's "common engineering sense applied at scale", built on 30 years of software-engineering terminology that every coding agent should know.
- **Heatmap cells** ([7:21](https://youtu.be/dQ-_i1tZiws?t=441)–[8:10](https://youtu.be/dQ-_i1tZiws?t=490)): each cell groups tracked scenarios. Turning one cell's state takes "one two months" for the whole team of engineers "and also AI agents" (the captions say "turn one block in red"; the direction is unclear).
- **Close** ([10:00](https://youtu.be/dQ-_i1tZiws?t=600)–[11:20](https://youtu.be/dQ-_i1tZiws?t=680)): he says the "final asset" is the adaptive architecture, not the model. No audience questions were taken.

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Production concurrency | "over 200 instances" | [4:41](https://youtu.be/dQ-_i1tZiws?t=281) |
| Latency range | "few minutes to up to 10 minutes", bound by legacy systems | [4:41](https://youtu.be/dQ-_i1tZiws?t=281) |
| SOP corpus vs runtime | "the proportion 20 to1" | [4:09](https://youtu.be/dQ-_i1tZiws?t=249) |
| Corrections | "over 100,000 corrections over last 9 months" | [7:21](https://youtu.be/dQ-_i1tZiws?t=441) |
| Effort per heatmap cell | "around one two months" for the whole team | [7:53](https://youtu.be/dQ-_i1tZiws?t=473) |

## What failed / tried first
- Vibe coding and spec-driven development plateau at this scale, according to the effort chart ([6:19](https://youtu.be/dQ-_i1tZiws?t=379)).
- Screenshot SOPs.
- MCP: "for us it's uh always not the best choice", because back-end responses are bloated and need distilling ([10:31](https://youtu.be/dQ-_i1tZiws?t=631)).

## Lessons
- Experts own the what, agents own the how. Most of the effort goes into translating and negotiating between them.
- "discovery needs agent freedom and production needs a cage" ([7:53](https://youtu.be/dQ-_i1tZiws?t=473)).
- A failure is "where the investigation starts not where it ends"; map each one to a specific fix.
- Use traces as shared evidence so the expert and the engineer agree on what happened.
- Keep review and approval in the loop on critical paths.

## Quotes
- "The agent loop is not the system. The refining loop around the agent is the system" ([3:38](https://youtu.be/dQ-_i1tZiws?t=218))
- "Experts own the what, agents own the how." ([3:05](https://youtu.be/dQ-_i1tZiws?t=185))
- "It's there to make the dumb mistakes impossible." ([8:25](https://youtu.be/dQ-_i1tZiws?t=505))

## Tools and companies
Maersk, SOPs, function calling, traces and heatmaps, legacy back ends (and an SAP slide mix-up). MCP was deliberately not used.

## Q&A
None in the recording.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the correction-must-become-an-executable-change rule, plus replay with writes disabled, is a strong regression discipline.
- **Software factory:** SOP corpus → runtime → triage → correction → replay is a factory loop for operations, not code. Compare [[Trust in Software Factories]].
- **Personal brand:** the refining loop is the system works well as a headline.
- **Founder:** for the survival app, write emergency procedures as agent SOPs (preconditions, decisions, recovery) from day one.

## Key concepts
[[Agent SOPs]] · [[Tribal knowledge]] · [[Exception handling]] · [[Correction loop]] · [[Composite tools]] · [[Harness as cage]]

## Open questions
- What is the success rate per scenario? (not stated)
- How are country-specific SOP conflicts resolved? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=dQ-_i1tZiws
