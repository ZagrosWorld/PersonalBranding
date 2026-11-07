---
title: "Decoupling the Brain from the Hands: Claude Managed Agents (Part 1 of 4)"
speaker: ["Priyanka (surname not captioned)", "Gabe Semach (as captioned)"]
company: Anthropic
date: 2026-10-12
url: https://www.youtube.com/watch?v=Uv0nAf_7tyU
batch: "Managed Agents & Agent Factories"
format: "workshop part 1 (~17.5 min): architecture story then start of hands-on console quickstart"
tags: [managed-agents, pets-vs-cattle, brain-hands-decoupling, credential-proxy, append-only-log, workshop]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# Decoupling the Brain from the Hands — Claude Managed Agents (Part 1 of 4), Anthropic

Speakers are self-introduced. Priyanka is a member of technical staff who leads the engineering team that built Claude Managed Agents and has been at Anthropic "a little bit over two years" ([0:21](https://youtu.be/Uv0nAf_7tyU?t=21), [0:35](https://youtu.be/Uv0nAf_7tyU?t=35)). Gabe ("Gabe Semach" as captioned, spelling unverified, [0:45](https://youtu.be/Uv0nAf_7tyU?t=45)) is in her team. The metadata gives no names. This is a vendor workshop. **Figure discrepancy:** this part says time-to-first-token dropped by "about 90%" ([10:33](https://youtu.be/Uv0nAf_7tyU?t=633)). The K0X9QDRkIdg talk in this batch said 60% at P50 and over 90% at P95. Caption issues: "TAM to force token" = time to first token, set 45/sonnet 45 = Sonnet 4.5, "opus 48" (unverified), "grap" = grep, "sis calls" = syscalls. **Coverage:** all 455 available caption segments read (0:01–17:36). Caption-free stretches: 0:01–0:12 (music), 2:32–2:42 (during a slide-deck request), and 17:22–17:36 (music at the cut). Their cause is unknown and the audio was not checked. Slides were not seen. Part 2 (Gabe's hands-on) is not in this category.

## TL;DR
- Agent = "a model in a loop" with tools ([2:15](https://youtu.be/Uv0nAf_7tyU?t=135)). A harness fills in what the model can't do. Example: Sonnet 4.5's "context anxiety" ([3:36](https://youtu.be/Uv0nAf_7tyU?t=216)) needed context resets, and Opus 4.5 didn't.
- Sandboxes are needed for untrusted code, with one container per task to limit the blast radius.
- First architecture ("December of last year", [5:20](https://youtu.be/Uv0nAf_7tyU?t=320), early access): session log, harness and sandbox all in one container. There were no service boundaries, so file edits were syscalls, but "we adopted a pet" ([6:10](https://youtu.be/Uv0nAf_7tyU?t=370)). By the "pet and cattle" analogy ([6:13](https://youtu.be/Uv0nAf_7tyU?t=373)) it was a hand-tended, irreplaceable instance.
  - Debugging was hard: a dropped packet looked like a dead container, and they had to debug via "websocket stream into the container" ([7:09](https://youtu.be/Uv0nAf_7tyU?t=429)).
  - Customer data on the containers blocked investigation.
  - Reaching an MCP server inside a customer VPC meant "peering networks" or shipping the harness to the customer ([7:33](https://youtu.be/Uv0nAf_7tyU?t=453)).
- New design, with three interfaces:
  - Session: an append-only log ([8:01](https://youtu.be/Uv0nAf_7tyU?t=481)).
  - Brain: harness plus Claude.
  - Hands: sandboxes and MCP, provisioned on demand.
  - Everything except the log is cattle. A sandbox failure is just a tool error that Claude handles. A dead harness is replaced and resumes from the log.
- Credentials never enter the sandbox. A "proxy" injects tokens on egress ([9:29](https://youtu.be/Uv0nAf_7tyU?t=569)), so the model "never sees" them ([9:36](https://youtu.be/Uv0nAf_7tyU?t=576)), which blocks prompt-injection exfiltration.
- "nothing is ever" thrown away ([9:57](https://youtu.be/Uv0nAf_7tyU?t=597)), so the compaction strategy can change: summarize everything, or take the last N events.
- Starting inference before the sandbox is up cut time to first token by about "90%" ([10:33](https://youtu.be/Uv0nAf_7tyU?t=633)). One brain can reach many hands (container, customer VPC, MCP).
- Hands-on API walkthrough:
  - environments: networking (unrestricted or restricted to listed domains/MCP servers) and packages;
  - agent: name, model (e.g. "opus 48", [14:48](https://youtu.be/Uv0nAf_7tyU?t=888)), system prompt, and the agent toolset (bash, read/write, grep);
  - session: agent ID plus environment ID; starts idle until an event arrives;
  - event stream: user message, agent reply, "custom tool" use/result ([15:56](https://youtu.be/Uv0nAf_7tyU?t=956)), session error, status idle, and "interrupt" ([16:28](https://youtu.be/Uv0nAf_7tyU?t=988));
  - a console "quick start" ([17:17](https://youtu.be/Uv0nAf_7tyU?t=1037)) builds a joke-teller agent without code.

## Architecture
```mermaid
flowchart LR
  subgraph Old[First design pet]
    C1[One container session log harness sandbox]
  end
  subgraph New[Decoupled cattle]
    LOG[Append only session log] --> BR[Brain harness plus Claude]
    BR --> SB[Sandbox on demand]
    BR --> VPC[Customer VPC hands]
    BR --> MCP[MCP servers]
    SB --> PX[Credential proxy injects tokens]
  end
  Old --> New
```

## Evidence
- First-party architecture history. The ~90% TTFT figure conflicts in granularity with the other CMA talk.

## Lessons
- Make the durable log the only "pet". Route secrets through an egress proxy so the model never holds them.

## Quotes
- "we adopted a pet." ([6:10](https://youtu.be/Uv0nAf_7tyU?t=370))

## Q&A
Only logistics questions (slide-deck link, visibility). Substantive Q&A is in Part 3.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the pets-vs-cattle framing explains agent reliability engineering clearly. The credential proxy is a strong anti-exfiltration pattern.
- **Software factories:** the append-only log as the single source of truth matches durable-execution thinking (Inngest, batch 14).

## Key concepts (prospective pages)
[[Brain hands decoupling]] · [[Pets vs cattle]] · [[Append-only session log]] · [[Credential proxy]] · [[Flexible compaction]] · [[Claude Managed Agents]]

## Open questions
- Which TTFT figure is canonical, and at which percentile?

## References
- Talk: https://www.youtube.com/watch?v=Uv0nAf_7tyU
