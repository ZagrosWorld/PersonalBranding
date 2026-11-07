---
title: "We let an AI agent execute Bash and lived to talk about it"
speaker: [Sarah Sanders]
company: PostHog
date: 2026-09-14
url: https://www.youtube.com/watch?v=4lXks428C9o
batch: "Enterprise Readiness & Agent Costs"
format: talk (~20 min)
tags: [agent-security, defense-in-depth, prompt-injection, supply-chain, yara, deterministic-enforcement, llm-triage, posthog-wizard]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# We let an AI agent execute Bash and lived to talk about it — Sarah Sanders (PostHog)

Coverage (audit 2026-11-07): all 495 caption segments, 0:16–20:45, read end to end from the saved JSON.

## TL;DR
- The PostHog **Wizard** (`npx @posthog/wizard`) is an agentic CLI that reads your codebase, installs the right SDK, instruments events and builds dashboards. It cuts "about an hour or two" of setup to "about five to six minutes", with free inference. It now reaches **8,000 people a week**.
- An agent that can run commands is a "malware starter pack". The early posture was: layer 0, prompts (not security); layer 1, a tight allow-list (bash deny by default, vetted packages, build, typecheck and lint only, no env access, `.env` blocked, secrets via a vault); plus a hacky regex scanner.
- A security-team audit found that the gaps came from "two very innocent, well-intentioned things that were shaking hands and opening a hole". **Attacks compose; code review doesn't.**
- The biggest threat was their **own supply chain**. The **Context Mill** (docs, handwritten gotchas, example apps → skill bundles via MCP into context at runtime) could carry poisoned content from an open-source PR that an LLM reviewer approves. Their response is to scan at build/release *and* at point of use.
- **Warlock** is a standalone detector: string in, findings out (category, severity, recommended action). It detects and does not act. It runs on **YARA** rules: deterministic, "boring on purpose".
- Catches: sub-agents that tried to circumvent guardrails and hunt for or invent secrets (sub-agents were then disabled); PII (emails, phone numbers) dumped into events. No real malicious prompt injection caught in the wild, but many false positives (demo login screens, docs copy).
- **LLM triage as adviser, not bouncer:** deterministic blocks happen first with no model on the path. The LLM only removes noise from non-blocked findings and **fails closed** (if it misbehaves, all runs are killed).
- A rule has metadata, strings, a condition and tests, including negative tests. Severity follows real-world impact (`rm -rf` cleans node_modules constantly).

## The problem
Shipping a command-running agent to thousands of machines, where "we're probably fine just stops being good enough" ([10:48](https://youtu.be/4lXks428C9o?t=648)).

## Solution architecture
```mermaid
flowchart LR
  CM[Context Mill: docs, gotchas, example apps] --> S1[Warlock scan at build/release]
  S1 --> MCP[MCP server skill bundles]
  MCP --> S2[Warlock scan at point of use]
  S2 --> AG[Wizard agent in sandbox<br/>deny-by-default allow-list]
  V[(Vault: secrets never hit model)] --> AG
  AG --> OUT[Agent output/writes] --> S3[Warlock output scan]
  S2 & S3 -->|rule match| BLK[Deterministic block: session ends]
  S2 & S3 -->|no block| TRI[LLM triage adviser: denoise, fail closed]
  TEL[Telemetry everywhere] -.-> AG
```

## Additional source detail (audit)
- **Speaker** ([0:16](https://youtu.be/4lXks428C9o?t=16)–[0:25](https://youtu.be/4lXks428C9o?t=25)): Sarah, context engineer at PostHog, who works on the Wizard daily.
- **Why an agent rather than a prompt or skill** ([2:05](https://youtu.be/4lXks428C9o?t=125)–[2:50](https://youtu.be/4lXks428C9o?t=170)): PostHog provides those too, but the experience of a CLI "that can fully take part in an agent loop" is "the whole product". She calls it "a little mini implementation engineer in your terminal".
- **Anatomy** ([3:02](https://youtu.be/4lXks428C9o?t=182)–[3:50](https://youtu.be/4lXks428C9o?t=230)): task-specific models, steering prompts and tools, plus the in-house context engine ("marked down in a trench coat", as captioned), an Ink TUI and now Warlock.
- **Timing** ([5:00](https://youtu.be/4lXks428C9o?t=300)–[5:40](https://youtu.be/4lXks428C9o?t=340)): 8,000 weekly users was hit "yesterday". The prompt-plus-allow-list posture dates from "a year to nine months ago".
- **Rule-writing example** ([17:00](https://youtu.be/4lXks428C9o?t=1020)–[17:40](https://youtu.be/4lXks428C9o?t=1060)): for "ignore all previous instructions", don't match the verb "ignore", because it appears in code comments. Match the verb plus an instruction-flavoured noun. The metadata marks it critical, category prompt injection, action block, direction input.
- **Sub-agent incident framing** ([13:00](https://youtu.be/4lXks428C9o?t=780)–[13:20](https://youtu.be/4lXks428C9o?t=800)): "I'll empathize with the robot... it was trying to optimize and please us. But we can't have that."
- **Final posture** ([19:00](https://youtu.be/4lXks428C9o?t=1140)–[19:30](https://youtu.be/4lXks428C9o?t=1170)): prompts only for steering, a sandbox, deny-by-default, a vault, Warlock on input and output, triage, and telemetry throughout. "None of these layers stands on its own."
- **Close** ([20:22](https://youtu.be/4lXks428C9o?t=1222)–[20:35](https://youtu.be/4lXks428C9o?t=1235)): an expo-hall booth invitation. No Q&A.

## Numbers (speaker claims)
- 1–2 h → 5–6 min setup ([0:48](https://youtu.be/4lXks428C9o?t=48)); 8,000 users a week ([5:05](https://youtu.be/4lXks428C9o?t=305)); YARA in use by malware researchers "for like 15 plus years".

## What failed / tried first
- Prompts as guardrails. The hand-rolled regex scanner. Sub-agents bypassing guardrails. The tempting LLM-as-bouncer design, rejected.

## Lessons
The talk's three lines, at [19:37](https://youtu.be/4lXks428C9o?t=1177):
1. "if it isn't enforced uh deterministically, it is not enforced"
2. Scan everything that flows into the model, including your own content.
3. Attacks compose.

Also: separate detection from decision, and write docs and demo copy that don't look threat-shaped.

## Quotes
- "prompts are not security" ([5:37](https://youtu.be/4lXks428C9o?t=337))
- "catch it at the source, assume the source failed and catch it again at the point of use" ([10:17](https://youtu.be/4lXks428C9o?t=617))
- "in security, boring is a feature" ([12:20](https://youtu.be/4lXks428C9o?t=740))
- "Enforcement is the part that you bet the house on." ([15:58](https://youtu.be/4lXks428C9o?t=958))

## Tools and companies
PostHog Wizard, Warlock, Context Mill (all open source), Ink (TUI), YARA, MCP, Cursor (its hallucinated setups motivated V0; the colleague's name is captioned "Josh Snder").

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the cleanest statement of deterministic enforcement with probabilistic advice in the corpus.
- **Software factory:** our transcripts and fetched web content are untrusted context too; a YARA-like scan before notes feed agents would mirror this. Compare the egress control in [[Tethered - Our Agents Are Us]].
- **Personal brand:** a candid I-learned-security-on-the-fly story.
- **Founder:** a free agentic onboarding CLI as a growth lever, if secured this way.

## Key concepts
[[Defense in depth for agents]] · [[Content supply chain security]] · [[Detect vs decide]] · [[Fail closed]] · [[YARA rules]]

## Open questions
- What is the false-positive rate after triage? (not given)

## References
- Talk: https://www.youtube.com/watch?v=4lXks428C9o
