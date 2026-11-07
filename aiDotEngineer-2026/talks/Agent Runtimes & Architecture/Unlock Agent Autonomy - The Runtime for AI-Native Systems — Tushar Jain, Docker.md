---
title: "Unlock Agent Autonomy: The Runtime for AI-Native Systems"
speaker: ["Tushar Jain"]
company: Docker
date: 2026-08-20
url: https://www.youtube.com/watch?v=zaGyGgLW3SM
batch: "Agent Runtimes & Architecture"
format: talk (~22 min) with live CLI demos and an internal prototype; no Q&A in captions
tags: [agent-runtime, sandboxes, scoped-capabilities, intent-based-access, microvm, portability, orchestration, docker]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# Unlock Agent Autonomy: The Runtime for AI-Native Systems — Tushar Jain (Docker)

Speaker does not state his name in captions; name/company per metadata (Jim Clark's batch 12 talk names Tushar Jain as Docker's EVP of engineering). Caption issues: CLI captioned "spx" ([11:59](https://youtu.be/zaGyGgLW3SM?t=719), [22:16](https://youtu.be/zaGyGgLW3SM?t=1336)) — Jim Clark's talk captions sbx; same tool likely, unverified; "outside steady VM" ([6:42](https://youtu.be/zaGyGgLW3SM?t=402)) ≈ outside the VM; "right access" ([2:24](https://youtu.be/zaGyGgLW3SM?t=144)) = write access; "codeex" = Codex; kill/kit/scale ≈ skill; "Slack MCB" = MCP. "GLM 5.2" ([4:35](https://youtu.be/zaGyGgLW3SM?t=275)) as captioned. Several demo steps are narrated as "trust me" / already done — results not shown in captions. **Coverage:** all 563 available caption segments (0:01–22:30) read; caption-free 0:01–0:12 (intro), cause unknown, audio not checked. Terminal not seen. No Q&A captioned (he offers questions afterwards).

## TL;DR
- Next challenge after intelligence: making agents "safer" ([0:57](https://youtu.be/zaGyGgLW3SM?t=57)) so they can get access and autonomy.
- Anecdote: a nightly report agent ([1:46](https://youtu.be/zaGyGgLW3SM?t=106)) on team activity and review tone, private to him as a manager, one day decided to "post this report as a PR on the repo" ([1:52](https://youtu.be/zaGyGgLW3SM?t=112)); it "should never have had" write access ([2:24](https://youtu.be/zaGyGgLW3SM?t=144)).
- Harder case: investigating a "latency spike" ([2:39](https://youtu.be/zaGyGgLW3SM?t=159)), the agent reasonably asks for more logs, GitHub, Slack — each step crosses "the trust boundary" ([3:17](https://youtu.be/zaGyGgLW3SM?t=197)), so "the blast radius expands" ([3:30](https://youtu.be/zaGyGgLW3SM?t=210)). Access needs change "at runtime" ([3:47](https://youtu.be/zaGyGgLW3SM?t=227)).
- Can't rely on one model — multi-lab and open models (e.g. "GLM 5.2", [4:35](https://youtu.be/zaGyGgLW3SM?t=275)) — or one harness ([4:56](https://youtu.be/zaGyGgLW3SM?t=296)); "the open claw moment" ([5:17](https://youtu.be/zaGyGgLW3SM?t=317)) will spread claws beyond coding. Need a runtime across agents, harnesses, models.
- "three core pillars" ([6:14](https://youtu.be/zaGyGgLW3SM?t=374)): "containment" ([6:17](https://youtu.be/zaGyGgLW3SM?t=377)) — run the agent inside the untrusted boundary, controls outside the VM ([6:42](https://youtu.be/zaGyGgLW3SM?t=402)); scoped capabilities — e.g. a "just in time" tool ([7:24](https://youtu.be/zaGyGgLW3SM?t=444)) composing Slack MCP tools limited to incident conversations, in a scoped sandbox; "intent based access" ([8:30](https://youtu.be/zaGyGgLW3SM?t=510)) — Slack read for the incident is rational, sudden "email access" ([8:59](https://youtu.be/zaGyGgLW3SM?t=539)) is denied or sent for "human approval" ([9:06](https://youtu.be/zaGyGgLW3SM?t=546)), enforced at a model-independent control layer. Admitted as not fully solved.
- Functional: the runtime must "follow the work" ([9:56](https://youtu.be/zaGyGgLW3SM?t=596)) — local, cloud, VPCs, orchestration. Docker's past decade solved "portability" ([10:36](https://youtu.be/zaGyGgLW3SM?t=636)); now a "brand new VM technology" ([10:55](https://youtu.be/zaGyGgLW3SM?t=655)) plus MCP/policy/governance.
- Demos: "spx" ([11:59](https://youtu.be/zaGyGgLW3SM?t=719)) microVM across OSes; Codex in a sandbox where credentials are "stubs" ([12:46](https://youtu.be/zaGyGgLW3SM?t=766)) injected by the network layer; PR-review sandbox with access to GitHub and "Anthropic. And that's it" ([14:29](https://youtu.be/zaGyGgLW3SM?t=869)), and a separate Codex sandbox with only the "notion MCP" ([15:11](https://youtu.be/zaGyGgLW3SM?t=911)); same sandbox in the cloud ("D-cloud", [16:41](https://youtu.be/zaGyGgLW3SM?t=1001)); fan-out "six PRs" ([17:22](https://youtu.be/zaGyGgLW3SM?t=1042)) in parallel; orchestrator told to "find 10 random PRs" ([18:42](https://youtu.be/zaGyGgLW3SM?t=1122)) and summarize to Notion.
- Prototype (internal, "not built yet", [19:52](https://youtu.be/zaGyGgLW3SM?t=1192)): agent without GitHub asks the runtime via an intent tool; runtime creates a "scoped sub sandbox" ([20:45](https://youtu.be/zaGyGgLW3SM?t=1245)) with GitHub; an injected request to export to "paypin.com" ([21:16](https://youtu.be/zaGyGgLW3SM?t=1276)) would be rejected. Install: "brew install spx" ([22:16](https://youtu.be/zaGyGgLW3SM?t=1336)).

## Architecture
```mermaid
flowchart LR
  U[User task intent] --> RT[Runtime control layer outside VM]
  RT --> SB[Main microVM sandbox no creds]
  SB -->|intent request| RT
  RT -->|approve| SUB[Scoped sub sandbox GitHub only]
  RT -->|unrelated or injected| DENY[Deny or human approval]
  RT --> NS[Notion-only sandbox]
  RT --> CL[Same policy local, cloud, orchestrator fan-out]
```

## Evidence
- Live demos partly skipped for time ("trust me"); prototype stage for intent-based access. No metrics.

## Lessons
- Decompose tasks across sandboxes by capability; make credentials stubs injected at the boundary; judge access requests against task intent.

## Quotes
- "The runtime needs to follow the work." ([9:56](https://youtu.be/zaGyGgLW3SM?t=596))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: the runtime as the factory floor — containment, scoped stations, intent-based routing. Builds directly on Jim Clark's zero-credentials talk (batch 12).
- Reliable AI: intent judgment is acknowledged as unsolved; good honesty point.

## Key concepts
[[Agent runtime]] · [[Containment]] · [[Scoped capabilities]] · [[Intent-based access]] · [[Just-in-time tools]] · [[MicroVM sandboxes]] · [[Trust boundary]]

## Open questions
- Who or what judges intent — a model, rules, or both — and how is it audited?

## References
- Talk: https://www.youtube.com/watch?v=zaGyGgLW3SM
