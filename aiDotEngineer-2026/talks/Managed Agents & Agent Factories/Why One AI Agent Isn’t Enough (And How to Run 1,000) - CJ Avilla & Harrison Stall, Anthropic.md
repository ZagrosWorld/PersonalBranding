---
title: "Why One AI Agent Isn't Enough (And How to Run 1,000)"
speaker: ["CJ Avilla", "Harrison Stall"]
company: Anthropic
date: 2026-10-16
url: https://www.youtube.com/watch?v=kiClTcJUnhc
batch: "Managed Agents & Agent Factories"
format: workshop (~101 min, console demo, extensive Q&A)
tags: [claude-managed-agents, flows, dynamic-workflows, multi-agent, bug-hunter, agent-safety, credential-vaults, budgets]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# Why One AI Agent Isn't Enough (And How to Run 1,000) — CJ Avilla & Harrison Stall (Anthropic)

Both introduce themselves as members of technical staff at Anthropic ([6:00](https://youtu.be/kiClTcJUnhc?t=360), [6:06](https://youtu.be/kiClTcJUnhc?t=366)). Harrison's surname comes from metadata. Captions mix up "Claude" and "Cloud". Model names ("Opus 5.5", "Sonnet 5.5", "Fable", "Haiku"), product names ("Ultra Code", "Claude Tag", "Dreams") and the Linux version are as captioned and unverified. Q&A questions are mostly paraphrased by the speakers, because audience audio is absent. **Coverage:** I read all 3,059 available caption segments (0:01–101:36). The only caption-free stretch is 0:01–0:12 (music); cause unknown, not audio-checked. Slides and code were not seen.

## TL;DR
- **Framing (CJ):**
  - Ken Thompson's month building Unix ([0:15](https://youtu.be/kiClTcJUnhc?t=15)) shows "conceptual integrity" ([0:57](https://youtu.be/kiClTcJUnhc?t=57)).
  - OS/360 was estimated at about "5,000 sort of man-years" ([1:40](https://youtu.be/kiClTcJUnhc?t=100)). The Mythical Man-Month proposed the "surgical team" ([2:19](https://youtu.be/kiClTcJUnhc?t=139)).
  - Linux 7.2 ([2:53](https://youtu.be/kiClTcJUnhc?t=173)) had contributions from "2,600" developers ([3:00](https://youtu.be/kiClTcJUnhc?t=180)). That followed the 1998 "Linus doesn't scale" episode ([4:19](https://youtu.be/kiClTcJUnhc?t=259)): the project moved from a star of 36 actors ([5:08](https://youtu.be/kiClTcJUnhc?t=308)) to layers of trusted maintainers.
  - The analogy: an agent orchestrator is the new bottleneck.
- **Product (Harrison):** "flows" in Claude Managed Agents ([7:06](https://youtu.be/kiClTcJUnhc?t=426)). Managed Agents launched in "April" ([7:04](https://youtu.be/kiClTcJUnhc?t=424)); flows were announced on the Friday before the talk.
  - Flows generalize Claude Code's dynamic workflows / "ultra code" ([7:48](https://youtu.be/kiClTcJUnhc?t=468)) into an API: a lead agent writes a plan and fans out phases of sub-agents.
  - Hand-waved capacity: a "single agent runs for an hour" ([9:19](https://youtu.be/kiClTcJUnhc?t=559)); coordinator-plus-roster runs longer; flows run arbitrarily nested.
  - Pain points they heard from users: hand-rolled harnesses, "container restarts" ([10:23](https://youtu.be/kiClTcJUnhc?t=623)), one coordinator tracking 60 agents, and no way to inspect the graph.
  - Multi-agent V1 came in "May" ([13:15](https://youtu.be/kiClTcJUnhc?t=795)) and needed pre-defined sub-agents.
  - Example task: migrate a million-line "mono repo" from Python to Rust ([14:22](https://youtu.be/kiClTcJUnhc?t=862)).
  - Platform controls: a single event stream, per-session "budgets" ([15:54](https://youtu.be/kiClTcJUnhc?t=954)), and interrupts.
- **Demo:** a stock watchlist scanner template in the console.
  - The agent config uses "Opus 5.5" and the type "multi-agent 2026-10-01" ([18:58](https://youtu.be/kiClTcJUnhc?t=1138), [19:01](https://youtu.be/kiClTcJUnhc?t=1141)). It runs on an environment (Claude's computer); only "six" concurrent agents were seen in the earlier session ([22:39](https://youtu.be/kiClTcJUnhc?t=1359)).
  - The API trigger is just enabling multi-agent and saying "run a workflow" ([24:34](https://youtu.be/kiClTcJUnhc?t=1474)).
  - Options: pre-configured sub-agents, skills, MCP, custom tools, and self-hosted sandboxes.
  - Per-ticker isolated scan contexts feed a review phase. They show a flow-vs-single-agent comparison (flow costs more but finds more; slide numbers not captioned).
  - You can assign models per phase: "Haiku" for scanning ([28:32](https://youtu.be/kiClTcJUnhc?t=1712)), "Fable" for review ([29:02](https://youtu.be/kiClTcJUnhc?t=1742)).
  - Driving it from Claude Code with the Ant CLI ([30:27](https://youtu.be/kiClTcJUnhc?t=1827)). Prompts work best when "more ambiguous" ([30:59](https://youtu.be/kiClTcJUnhc?t=1859)).
  - Credits: Max 5x gets "$100 a month" of API credit ([31:54](https://youtu.be/kiClTcJUnhc?t=1914)).
- **Q&A highlights:**
  - Claude Code skill vs CMA: they are separate systems.
  - Plugins can't yet be distributed as flows.
  - Remote machines are reached through "custom tools" ([34:25](https://youtu.be/kiClTcJUnhc?t=2065)).
  - Cost tuning: the "hill climb" skill ([35:24](https://youtu.be/kiClTcJUnhc?t=2124)) (Karpathy auto-research style), transcript review, and Dreams for memory.
  - The topology is visible in the console, and the dashboard is built on the public API.
  - The model is not told its budget because Claude gets "anxious" ([39:20](https://youtu.be/kiClTcJUnhc?t=2360)). Hitting $5 ([39:31](https://youtu.be/kiClTcJUnhc?t=2371)) emits an event; raising the budget resumes the work.
  - Sub-agents have no direct messaging; they share a file system.
  - Scale: up to "1,000 agents" per flow ([46:05](https://youtu.be/kiClTcJUnhc?t=2765)). CJ's OS-building flow had run "85 hours" ([46:37](https://youtu.be/kiClTcJUnhc?t=2797)) and was not finished, with about a thousand commits (paraphrase).
  - Diminishing returns ([47:43](https://youtu.be/kiClTcJUnhc?t=2863)): no number available.
  - "infinite loops" ([48:51](https://youtu.be/kiClTcJUnhc?t=2931)): set a budget, and Claude detects misbehaving sub-agents (per their own evals).
  - Flows don't fit tasks a single agent can do in "30 seconds" ([50:29](https://youtu.be/kiClTcJUnhc?t=3029)).
  - Contexts are isolated per thread, but directories have no permissioning beyond tool permission policies ([52:29](https://youtu.be/kiClTcJUnhc?t=3149)).
  - Human feedback goes through custom tools ([53:24](https://youtu.be/kiClTcJUnhc?t=3204)).
  - Docs-writer agents on "Sonnet 5.5" ([53:56](https://youtu.be/kiClTcJUnhc?t=3236)).
  - Mid-run steering: interrupt and re-prompt; you can't splice steps into a running plan.
  - Sharing agents: "Terraform" ([58:06](https://youtu.be/kiClTcJUnhc?t=3486)) and export.
  - Per-session "effort knobs" ([60:29](https://youtu.be/kiClTcJUnhc?t=3629)).
  - Nesting depth (around 99 min): "just one layer of nesting" today, pending safety work (paraphrase of an answer that partly contradicts the arbitrarily-nested pitch).
  - Private MCP via "MCP tunnels" ([100:16](https://youtu.be/kiClTcJUnhc?t=6016)) over Cloudflare ([100:24](https://youtu.be/kiClTcJUnhc?t=6024)). Internally they are "Claude tag pilled" ([100:59](https://youtu.be/kiClTcJUnhc?t=6059)).
- **Patterns:**
  - Bug Hunter ([64:02](https://youtu.be/kiClTcJUnhc?t=3842)): slice the PR, find candidate bugs, cross-review, pick, then a "prover" phase that reproduces them ([66:02](https://youtu.be/kiClTcJUnhc?t=3962)). Results land as PR comments.
  - Explainer Studio ([68:13](https://youtu.be/kiClTcJUnhc?t=4093)): a video pipeline (research, fact-check, brief, scenes); about 20 hours of work cut to one prompt (claim).
- **Why single agents fail** ([72:19](https://youtu.be/kiClTcJUnhc?t=4339)):
  - Agentic laziness: after "35 services" look healthy, the agent stops checking ([72:50](https://youtu.be/kiClTcJUnhc?t=4370)).
  - Self-preferential bias ([74:14](https://youtu.be/kiClTcJUnhc?t=4454)).
  - Goal drift through compaction, e.g. losing "don't touch prod" ([75:22](https://youtu.be/kiClTcJUnhc?t=4522)).
  - Flows answer these with per-item fan-out, isolated adversarial review, and goals copied into every sub-agent.
- **Safety** ([77:21](https://youtu.be/kiClTcJUnhc?t=4641), "six" risks):
  - The six: prompt injection, credentials, exfiltration, overreach, permissions, visibility. The frame is "declare, contain, detect" ([80:09](https://youtu.be/kiClTcJUnhc?t=4809)).
  - Brain/hands separation: secrets in the sandbox are fakes, substituted at an "egress proxy" ([82:57](https://youtu.be/kiClTcJUnhc?t=4977)).
  - Budget example of "$1.25" ([84:08](https://youtu.be/kiClTcJUnhc?t=5048)) paired with Outcomes rubrics; interrupt with "user.interrupt" ([85:11](https://youtu.be/kiClTcJUnhc?t=5111)).
  - Agents can review transcripts for anomalies.
  - Turn on "auto mode" ([86:56](https://youtu.be/kiClTcJUnhc?t=5216)), since humans approve "97%" of the time ([87:17](https://youtu.be/kiClTcJUnhc?t=5237)).
  - Vault credentials (Twilio example [88:02](https://youtu.be/kiClTcJUnhc?t=5282)) with an "injection location" ([88:49](https://youtu.be/kiClTcJUnhc?t=5329)) and allowed hosts.
  - Tools can be disabled with the "enabled" field ([90:21](https://youtu.be/kiClTcJUnhc?t=5421)), and allowlisted per tool for MCP.
  - Environment network allowlist, e.g. only api.twilio.com ([91:17](https://youtu.be/kiClTcJUnhc?t=5477)).
  - Liability ([95:05](https://youtu.be/kiClTcJUnhc?t=5705)): defense in depth, "not a lawyer".

## Architecture
```mermaid
flowchart TD
  T[Trigger API schedule webhook] --> L[Lead agent writes plan]
  L --> P1[Phase 1 fan out isolated threads]
  P1 --> P2[Phase 2 review adversarial]
  P2 --> P3[Phase 3 prove or synthesize]
  P3 --> O[Outputs files PR comments]
  FS[Shared file system] --- P1
  FS --- P2
  ES[Durable event stream] --> MON[Monitor interrupt budget]
  MON --> L
  subgraph Hands
    SB[Sandbox with fake secrets] --> EP[Egress proxy injects real creds allowlist]
  end
  P1 --> SB
```

## Evidence
- Live console demo and template screens. Comparisons are on slides only. The 1,000-agent OS run was unfinished at talk time. Capability and safety claims are vendor claims.

## Lessons
- Fan out per item so no agent can skip work. Separate generator and reviewer contexts. Copy the goal into every context.
- Keep credentials out of sandboxes entirely. Use budgets, interrupts and allowlists as containment.

## Quotes
- "Linus doesn't scale." ([4:19](https://youtu.be/kiClTcJUnhc?t=259))
- "declare, contain, detect" ([80:09](https://youtu.be/kiClTcJUnhc?t=4809))

## Q&A
Covered in the TL;DR; there were more than 30 audience questions, roughly 32:01–61:xx and 92:xx–101:xx.

## Our analysis: layered context for Mahdi
- **Software factories:** this is a direct factory product, a plan → phases → verification pipeline driven by one prompt. The Brooks/Linux framing maps neatly onto agent org design.
- **Reliable AI, a critical view:** effectiveness claims rely on unseen slides and internal evals. Nesting depth is stated inconsistently. Sub-agents coordinate over a shared file system without path permissioning, a gap the speakers acknowledged.
- **Strongest transferable idea:** the fake-secret plus egress-substitution pattern, which works regardless of vendor.

## Key concepts (prospective pages)
[[Dynamic workflows]] · [[Agentic laziness]] · [[Self-preferential bias]] · [[Goal drift]] · [[Brain-hands separation]] · [[Egress credential injection]] · [[Bug Hunter pattern]] · [[Session budgets]] · [[Declare contain detect]]

## Open questions
- How do flows' "phases" relate to the one-layer nesting limit?
- What is the actual cost and recall delta in the scanner comparison?

## References
- Talk: https://www.youtube.com/watch?v=kiClTcJUnhc
