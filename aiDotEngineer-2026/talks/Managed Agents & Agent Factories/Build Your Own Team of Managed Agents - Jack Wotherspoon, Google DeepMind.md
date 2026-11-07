---
title: "Build Your Own Team of Managed Agents"
speaker: ["Jack Wotherspoon"]
company: Google DeepMind
date: 2026-10-26
url: https://www.youtube.com/watch?v=Y_p3y6zP5QE
batch: "Managed Agents & Agent Factories"
format: talk with demos (~19.5 min, no Q&A in captions)
tags: [gemini-managed-agents, interactions-api, shared-environments, credential-proxy, triggers, multi-agent-handoff]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# Build Your Own Team of Managed Agents — Jack Wotherspoon (Google DeepMind)

He self-identifies as "a DevEx engineer at Google DeepMind" ([0:16](https://youtu.be/Y_p3y6zP5QE?t=16)); his name is captioned "Witherspoon" and the metadata says Wotherspoon. This is a vendor product talk. The model name "Gemini 4 Argon" (launched "yesterday", per [7:45](https://youtu.be/Y_p3y6zP5QE?t=465)), the "long decode" feature and the 64K output limit are given as captioned and are unverified. "SMTP servers" ([10:54](https://youtu.be/Y_p3y6zP5QE?t=654)) is almost certainly a caption error for MCP servers. **Coverage:** I read all 538 available caption segments (0:01–19:36). There are caption-free stretches at 0:01–0:12 (music) and 18:26–18:37 (during the demo); their cause is unknown and the audio was not checked. Demo screens were not seen.

## TL;DR
- **Why cloud/managed agents:** verification on your own laptop is disruptive, and your laptop "doesn't scale" ([1:34](https://youtu.be/Y_p3y6zP5QE?t=94)). Personal setups don't transfer to colleagues or apps. Doing it yourself means containers, harness engineering, networking and firewalls.
- **Gemini managed agents:** a "single API call" ([2:54](https://youtu.be/Y_p3y6zP5QE?t=174)) gets you a sandbox plus the "anti-gravity harness" ([3:05](https://youtu.be/Y_p3y6zP5QE?t=185)), the same harness used in Google's Antigravity products.
- **Interactions API** ([3:29](https://youtu.be/Y_p3y6zP5QE?t=209)): an agent-first SDK, GA "earlier this year". You set the agent and "environment equals remote" ([4:19](https://youtu.be/Y_p3y6zP5QE?t=259)). It has built-in server tools ("Google Search", [4:46](https://youtu.be/Y_p3y6zP5QE?t=286); file system; code execution) plus custom functions and MCP. Sandboxes run on Google Cloud, and you can mount agents.md files, skills and repos.
- **Building blocks:** harness, environment (its own entity), skills, "credentials" ([6:15](https://youtu.be/Y_p3y6zP5QE?t=375)) (tokens and MCP OAuth), and triggers (e.g. "8:30 a.m." before market open, [6:33](https://youtu.be/Y_p3y6zP5QE?t=393)) with webhooks to Slack.
- **Models:** "Gemini 4 Argon" ([7:45](https://youtu.be/Y_p3y6zP5QE?t=465)) for deep or financial work, Flash for speed. Claimed long decode: instead of roughly "64K" output tokens ([8:17](https://youtu.be/Y_p3y6zP5QE?t=497)), the "1 million" window is shared across input, thinking and output ([8:24](https://youtu.be/Y_p3y6zP5QE?t=504)).
- **Two stateful primitives:** interactions (conversation turns chained by ID) and environments (the sandbox file system). Passing the "environment ID" ([10:11](https://youtu.be/Y_p3y6zP5QE?t=611)) to a new agent gives a fresh context on shared files, which is a multi-agent handoff pattern. Saved agents via "agents.create" ([12:00](https://youtu.be/Y_p3y6zP5QE?t=720)).
- **Secrets:** a proxy puts a "placeholder" dummy token in the sandbox ([12:36](https://youtu.be/Y_p3y6zP5QE?t=756)) and injects the real token on matching egress (e.g. the GitHub API).
- **Demo** (SEC researcher → quant → report):
  - every action is a "step trace" ([15:03](https://youtu.be/Y_p3y6zP5QE?t=903));
  - the quant agent reuses the environment and reads "metrics.json" ([15:48](https://youtu.be/Y_p3y6zP5QE?t=948)) to forecast Nvidia;
  - a report agent follows;
  - a Drive-connected app produces a receipts visualization;
  - an AI Studio gallery ticker app for "VOO" ([18:17](https://youtu.be/Y_p3y6zP5QE?t=1097)) builds a PDF report citing the "Vanguard" site ([19:25](https://youtu.be/Y_p3y6zP5QE?t=1165)).

## Architecture
```mermaid
flowchart LR
  APP[App or trigger] --> IA[Interactions API agent call]
  IA --> H[Antigravity harness Gemini model]
  H --> T[Built in tools search files code]
  H --> ENV[Environment sandbox Google Cloud]
  ENV --> A2[Next agent same environment ID fresh context]
  H --> PX[Proxy swaps placeholder token]
  PX --> EXT[External APIs MCP]
```

## Evidence
- Demos only. The model and benchmark claims are vendor statements.

## Lessons
- Separate conversation state from workspace state, so agents can hand off through files with clean contexts.

## Quotes
- "you set environment equals remote." Paraphrased; see [4:19](https://youtu.be/Y_p3y6zP5QE?t=259).

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- **Software factories:** Gemini and Claude managed agents converge on the same design: a harness hosted by the vendor, sandboxes as a separate entity, proxy-injected credentials, and schedules. That convergence is itself a signal.
- **Reliable AI:** the placeholder-token proxy matches Anthropic's vault/proxy pattern.

## Key concepts (prospective pages)
[[Managed agents]] · [[Interactions API]] · [[Shared environments]] · [[Credential proxy]] · [[Scheduled triggers]] · [[Multi-agent handoff]]

## Open questions
- How are concurrent writes handled when several agents share one environment?

## References
- Talk: https://www.youtube.com/watch?v=Y_p3y6zP5QE
