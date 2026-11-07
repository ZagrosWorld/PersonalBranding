---
title: "The Future Is Domain-Specific Agents"
speaker: ["Justin Schroeder"]
company: StandardAgents
date: 2026-06-28
url: https://www.youtube.com/watch?v=spNAUEgq_A8
batch: "Agentic Engineering Practice"
format: "recorded talk (~30 min, slides, no Q&A)"
tags: [domain-specific-agents, composition, sub-agents, small-models, token-costs, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# The Future Is Domain-Specific Agents — Justin Schroeder (Standard Agents)

Metadata spells the name Schroeder; the captions render it "Justin Schrader" ([0:18](https://youtu.be/spNAUEgq_A8?t=18)). The company, Standard Agents, is in "stealth" ([0:28](https://youtu.be/spNAUEgq_A8?t=28)). He is known for open-source projects "Dmux" ([0:39](https://youtu.be/spNAUEgq_A8?t=39)) and "ArrowJS" ([0:45](https://youtu.be/spNAUEgq_A8?t=45)). Model names may be mis-captioned: "Fable 5", "OpenClaude", GLM 5.2.
- **Coverage:** all 803 available caption segments read (0:02–30:34). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Framing:** the Industrial Revolution ([1:02](https://youtu.be/spNAUEgq_A8?t=62)) harnessed energy; now we "harness intelligence" with agents ([1:36](https://youtu.be/spNAUEgq_A8?t=96)).
- **Definition:** agents are "deterministic software" ([2:29](https://youtu.be/spNAUEgq_A8?t=149)) harnessing non-deterministic model output toward an objective. Agent vs harness is "pedantic" ([2:49](https://youtu.be/spNAUEgq_A8?t=169)).
- **Everyone is building custom agents** (a "real estate" agency, [4:02](https://youtu.be/spNAUEgq_A8?t=242); insurers; the Fortune 500) because of "integration" ([4:48](https://youtu.be/spNAUEgq_A8?t=288)).
  - It's hard: loop orchestration, provider abstraction (praises the "Vercel AI SDK", [5:35](https://youtu.be/spNAUEgq_A8?t=335)), durable execution, validations, observability.
  - The closest standard is "Eve that just came out from Vercel" ([6:24](https://youtu.be/spNAUEgq_A8?t=384)).
  - Agents work on "my machine" ([7:03](https://youtu.be/spNAUEgq_A8?t=423)) but are not portable and not "composable" ([7:20](https://youtu.be/spNAUEgq_A8?t=440)).
- **MCP** became a "de facto" tool distribution mechanism ([8:33](https://youtu.be/spNAUEgq_A8?t=513)); only the tools column is fully supported in clients. "we didn't land a man" on the moon by giving one guy tools ([8:58](https://youtu.be/spNAUEgq_A8?t=538)).
- **Skills:** research shows many of them "makes your agent substantially worse" ([9:35](https://youtu.be/spNAUEgq_A8?t=575)). No citation given.
- **The stack is mostly context:** model → system prompt → tools → skills → MCP → messages. Adding MCPs and skills is "inheritance" ([12:16](https://youtu.be/spNAUEgq_A8?t=736)).
  - "Composition over inheritance" ([12:58](https://youtu.be/spNAUEgq_A8?t=778)): returns diminish by 100 or "1,000 skills" ([13:17](https://youtu.be/spNAUEgq_A8?t=797)).
- **Domain-specific agents:**
  - A "Figma agent" ([13:54](https://youtu.be/spNAUEgq_A8?t=834)) with its own prompt, precise tools and small history.
  - A coordinator talks to the others in "just English" ([14:48](https://youtu.be/spNAUEgq_A8?t=888)). Analogy: "Apollo" 11 mission control ([15:46](https://youtu.be/spNAUEgq_A8?t=946)), "biomimicry" ([16:14](https://youtu.be/spNAUEgq_A8?t=974)).
- **Claimed benefits (Standard Agents internal, unverified):**
  1. "over 80% token efficiency" ([16:58](https://youtu.be/spNAUEgq_A8?t=1018)); the sub-agent sees only "last email from Debbie" ([17:46](https://youtu.be/spNAUEgq_A8?t=1066)).
  2. Small models: DeepSeek "V4 Flash" vs "Fable 5" ([18:18](https://youtu.be/spNAUEgq_A8?t=1098)) is "137" times cheaper per task ([18:25](https://youtu.be/spNAUEgq_A8?t=1105)).
  3. Strict capability limits instead of bypassing "permissions" ([19:43](https://youtu.be/spNAUEgq_A8?t=1183)), reassuring "Doug in IT" ([20:19](https://youtu.be/spNAUEgq_A8?t=1219)).
  4. Scaling: "thousands of instances" ([20:41](https://youtu.be/spNAUEgq_A8?t=1241)).
- **Caveat:** "they don't exist" publicly ([20:56](https://youtu.be/spNAUEgq_A8?t=1256)).
- **Predictions:** an uptick by the "end of 2026" ([21:31](https://youtu.be/spNAUEgq_A8?t=1291)); "2027" the year of multi-agent orchestration ([21:55](https://youtu.be/spNAUEgq_A8?t=1315)).
  - Token costs rising: up "29%" IQ-adjusted ([22:57](https://youtu.be/spNAUEgq_A8?t=1377)) and "76%" unadjusted ([23:33](https://youtu.be/spNAUEgq_A8?t=1413)), from their own tracking site.
- **Ideal agent:**
  - Tools that are functions, prompts (e.g. "Nano Banana", [25:11](https://youtu.be/spNAUEgq_A8?t=1511)) or full agents.
  - "hooks" ([25:35](https://youtu.be/spNAUEgq_A8?t=1535)), e.g. injecting a fake time message ("6:45", [26:08](https://youtu.be/spNAUEgq_A8?t=1568)).
  - Agent rules (turn limits, "10,000" steps, [26:33](https://youtu.be/spNAUEgq_A8?t=1593)); a sandbox "file system" ([27:23](https://youtu.be/spNAUEgq_A8?t=1643)) and "code execution" ([27:39](https://youtu.be/spNAUEgq_A8?t=1659)).
  - Recursive sub-agents: Salesforce, Google Workspace, asset generation, legal with "GDPR" ([29:26](https://youtu.be/spNAUEgq_A8?t=1766)) and "OSHA" ([29:43](https://youtu.be/spNAUEgq_A8?t=1783)) sub-agents.
- Early access at "standardagents.ai" ([30:13](https://youtu.be/spNAUEgq_A8?t=1813)).

## Architecture
```mermaid
flowchart TD
  CO[Coordinator agent] -->|English| SF[Salesforce agent]
  CO -->|English| GW[Google Workspace agent]
  SF --> AS[Asset generator subagent]
  CO -->|English| LG[Legal team agent]
  LG --> GD[GDPR agent]
  LG --> OS[OSHA agent]
  SF --> FS[Sandbox filesystem and code exec]
```

## Evidence
- The 80%, 137x, 29% and 76% figures are self-reported with no methodology. The model names are uncertain.

## Lessons
- Isolate context per domain. Restrict capabilities per agent. Match model size to the task.

## Quotes
- "Composition over inheritance." ([12:58](https://youtu.be/spNAUEgq_A8?t=778))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** composition with least-privilege domain agents fits factory design. But coordination failure modes (English interfaces) aren't addressed, and that's the hard part.

## Key concepts (prospective pages)
[[Domain-specific agents]] · [[Composition over inheritance]] · [[Coordinator agents]] · [[Small language models]] · [[Agent hooks]]

## Open questions
- How do English-only interfaces between agents get tested?

## References
- Talk: https://www.youtube.com/watch?v=spNAUEgq_A8
