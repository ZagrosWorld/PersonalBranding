---
title: "Harness Engineering: Building the Production Cage for Powerful Domain Agents"
speaker: ["Mike Chambers"]
company: AWS
date: 2026-09-14
url: https://www.youtube.com/watch?v=gxVZ_1tuuq4
batch: "Agentic Engineering Practice"
format: "talk with live coding (~20 min, no Q&A)"
tags: [harness-engineering, agentcore, strands, memory, multi-tenant, infrastructure-as-code, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Harness Engineering — Mike Chambers (AWS)

He introduces himself as "Mike Chambers" ([0:37](https://youtu.be/gxVZ_1tuuq4?t=37)), a senior AI specialist developer advocate at AWS.
- **Caption renderings:** "Andrew Ing" for Andrew Ng; Kira or kirao for Kiro; "Aentka Foundation" for the Agentic AI Foundation; "Sonic 4.5" (probably Sonnet 4.5).
- **Coverage:** all 551 available caption segments read (0:16–20:28). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Background:**
  - A course with "Dr. Andrew Ing" ([1:11](https://youtu.be/gxVZ_1tuuq4?t=71)) approaching "half a million" enrollments ([1:18](https://youtu.be/gxVZ_1tuuq4?t=78)).
  - An MCP Lambda handler downloaded about "35,000" times a month ([1:35](https://youtu.be/gxVZ_1tuuq4?t=95)).
  - AWS is a founding member of the Agentic AI "Foundation" ([1:53](https://youtu.be/gxVZ_1tuuq4?t=113)).
- **Two kinds of agents:** ones we use (Claude Code, Cursor, Kiro) and "agents that we build" ([3:18](https://youtu.be/gxVZ_1tuuq4?t=198)). "token maxing" ([3:32](https://youtu.be/gxVZ_1tuuq4?t=212)) is fine for the first; the second needs care.
- **Harness definitions:**
  - A "dictionary" definition ([3:57](https://youtu.be/gxVZ_1tuuq4?t=237)): straps to control an animal, with model swapped in for animal.
  - Cites "Lang Chain" ([4:16](https://youtu.be/gxVZ_1tuuq4?t=256)) and "Martinfowler.com" ([4:20](https://youtu.be/gxVZ_1tuuq4?t=260)) (written by someone else).
  - "remove the model" and what's left is the harness ([4:54](https://youtu.be/gxVZ_1tuuq4?t=294)).
  - Teams now have "harness standards" ([5:38](https://youtu.be/gxVZ_1tuuq4?t=338)).
- **Agents we use:** the "agent toolkit for AWS" ([5:54](https://youtu.be/gxVZ_1tuuq4?t=354)), to avoid "slop ops" ([6:22](https://youtu.be/gxVZ_1tuuq4?t=382)). Agents should write "infrastructure as code" ([6:48](https://youtu.be/gxVZ_1tuuq4?t=408)), not click resources into existence.
- **Agents we build:** loop, scaling, payments, memory, identity, skills, runtime, context, and above all "Observability and evaluations" ([7:56](https://youtu.be/gxVZ_1tuuq4?t=476)). Don't put it all in "one container" ([8:04](https://youtu.be/gxVZ_1tuuq4?t=484)); scale components independently. That is harness engineering.
- **Live coding (Kiro IDE):**
  1. A minimal "Strand" agent ([9:05](https://youtu.be/gxVZ_1tuuq4?t=545)) he "wrote it myself" ([8:57](https://youtu.be/gxVZ_1tuuq4?t=537)) with calculator and "get time" tools ([9:28](https://youtu.be/gxVZ_1tuuq4?t=568)).
  2. A Kiro-written agent with a "session manager" ([10:24](https://youtu.be/gxVZ_1tuuq4?t=624)) and a "remember tool" ([10:58](https://youtu.be/gxVZ_1tuuq4?t=658)). Asked who wins the "World Cup" ([11:33](https://youtu.be/gxVZ_1tuuq4?t=693)), it recalled his Australian preference.
  3. The AgentCore CLI scaffolds an agent:
     - "Python it is" ([14:04](https://youtu.be/gxVZ_1tuuq4?t=844)).
     - Protocols HTTP, MCP and "AGUI" ([14:23](https://youtu.be/gxVZ_1tuuq4?t=863)); any framework and any model ("Sonic 4.5", [14:51](https://youtu.be/gxVZ_1tuuq4?t=891)).
     - "long-term and" short-term memory ([14:59](https://youtu.be/gxVZ_1tuuq4?t=899)) as separate async infrastructure.
     - The "Amazon Bedrock agent core" app linkage ([15:43](https://youtu.be/gxVZ_1tuuq4?t=943)) gives "multi-tenant isolation" ([15:53](https://youtu.be/gxVZ_1tuuq4?t=953)).
     - "agentcore dev" ([16:57](https://youtu.be/gxVZ_1tuuq4?t=1017)) runs a local web UI with live reload. "agent core deploy" ([17:37](https://youtu.be/gxVZ_1tuuq4?t=1057)) deploys via IaC, with traces and memory inspection.
  4. A config-only harness: perhaps "80%" of agent use cases ([18:23](https://youtu.be/gxVZ_1tuuq4?t=1103)) need just a model and system prompt in "JSON" ([18:42](https://youtu.be/gxVZ_1tuuq4?t=1122)), deployed with no agent code.
- AgentCore components are "composable" ([19:30](https://youtu.be/gxVZ_1tuuq4?t=1170)) and can be adopted individually (e.g. memory only).

## Architecture
```mermaid
flowchart TD
  CL[Client HTTP MCP AGUI] --> RT[AgentCore runtime multi tenant]
  RT --> AG[Strands agent any model]
  AG --> MEM[Managed memory short and long term]
  AG --> TL[Tools and MCP]
  RT --> ID[Identity]
  RT --> OBS[Traces and evaluations]
  IAC[agentcore deploy IaC] --> RT
  CFG[JSON harness model plus prompt] --> RT
```

## Evidence
- The demo ran locally; deployment was shown pre-done. The 80% figure is speculative ("an argument to be made"). Vendor talk.

## Lessons
- Separate scaling of memory, runtime and identity. Let agents generate IaC rather than act directly on the cloud.

## Quotes
- "slop ops" ([6:22](https://youtu.be/gxVZ_1tuuq4?t=382))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** the use-versus-build split is a useful framing for brand content. The production cage is mostly managed infrastructure, while evaluations get only a mention.

## Key concepts (prospective pages)
[[Harness engineering]] · [[Agents we use vs build]] · [[Slop ops]] · [[Config-only agents]] · [[Managed agent memory]]

## Open questions
- What do AgentCore evaluations provide in practice?

## References
- Talk: https://www.youtube.com/watch?v=gxVZ_1tuuq4
