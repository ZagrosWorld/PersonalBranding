---
title: "What a $900M Bank Error Teaches Us About AI Agents"
speaker: ["John Feminella"]
company: Two Sigma
date: 2026-10-27
url: https://www.youtube.com/watch?v=iniryju23Sk
batch: "Agent Runtimes & Architecture"
format: talk (~19 min, slides, no Q&A in captions)
tags: [enterprise-governance, agent-registry, risk-tiering, declared-purpose, shared-evals, approval-fatigue, classifiers, regulated-industry]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# What a $900M Bank Error Teaches Us About AI Agents — John Feminella (Two Sigma)

Self-identified as John Feminella, AI architecture and engineering at "Two Sigma" ([0:17](https://youtu.be/iniryju23Sk?t=17)), a New York hedge fund; legal disclaimer: views his own, not Two Sigma's ([0:22](https://youtu.be/iniryju23Sk?t=22)–[0:34](https://youtu.be/iniryju23Sk?t=34)). The Revlon/Citibank story is told as he recounts it, not checked against court records here. The OpenClaw inbox-deletion anecdote ([17:03](https://youtu.be/iniryju23Sk?t=1023)) names no one. Caption issues: "City" = Citi; "MPC servers" ([7:48](https://youtu.be/iniryju23Sk?t=468)) = MCP servers. **Coverage:** all 568 available caption segments (0:01–18:49) read; caption-free 0:01–0:12 (intro), cause unknown, audio not checked. Slides not seen. No Q&A captioned.

## TL;DR
- Controls are clearest when they fail. After "August 2020" ([1:05](https://youtu.be/iniryju23Sk?t=65)) loan agreements added an erroneous-payment clause. Story: "Revlon" ([1:48](https://youtu.be/iniryju23Sk?t=108)) loan across "300-plus lenders" ([1:55](https://youtu.be/iniryju23Sk?t=115)), Citibank as "administrative agent" ([2:03](https://youtu.be/iniryju23Sk?t=123)). On "August 11th" 2020 ([2:22](https://youtu.be/iniryju23Sk?t=142)) only about "8 million" of interest should move ([2:25](https://youtu.be/iniryju23Sk?t=145)). In "Flexcube" ([2:46](https://youtu.be/iniryju23Sk?t=166)) the easy way was to book it as a full payoff with principal to an internal "wash account" ([3:09](https://youtu.be/iniryju23Sk?t=189)); boxes weren't checked; the warning was expected, so the "approvers" ([3:49](https://youtu.be/iniryju23Sk?t=229)) approved and operators "overrode" it ([3:57](https://youtu.be/iniryju23Sk?t=237)). About "$900" million went out instead of $8 million ([4:09](https://youtu.be/iniryju23Sk?t=249)–[4:12](https://youtu.be/iniryju23Sk?t=252)); lenders holding debt worth "60 cents on the dollar" ([4:31](https://youtu.be/iniryju23Sk?t=271)) declined to return it. Everyone followed the procedure.
- Agents are "non-deterministic" — so are humans ([5:27](https://youtu.be/iniryju23Sk?t=327)–[5:31](https://youtu.be/iniryju23Sk?t=331)); firms give humans autonomy within boundaries. You can "have your cake and eat it" ([6:04](https://youtu.be/iniryju23Sk?t=364)): rejected approaches — lock everything in a "sandbox" ([6:13](https://youtu.be/iniryju23Sk?t=373)) (safe but useless), let agents run wild, or rely on "policy" documents in prompts ([6:34](https://youtu.be/iniryju23Sk?t=394)) (not enforceable).
- Five ([7:01](https://youtu.be/iniryju23Sk?t=421)) "composable" controls ([7:24](https://youtu.be/iniryju23Sk?t=444)):
  1. "agent registry" ([9:00](https://youtu.be/iniryju23Sk?t=540)) — "You can't govern what you can't see" ([9:01](https://youtu.be/iniryju23Sk?t=541)); owners, tools, endpoints, product; automatic via approved frameworks; avoids heavy gates that push people to "shadow" IT ([8:50](https://youtu.be/iniryju23Sk?t=530)).
  2. Risk scoring — a trivial summarizer shouldn't wait "2 months" ([10:30](https://youtu.be/iniryju23Sk?t=630)) like a production deployer; enterprise agents are purpose-built, unlike "open-ended" coding agents ([11:03](https://youtu.be/iniryju23Sk?t=663)).
  3. Declared purpose and guardrails — an entitlement to "a role account" ([12:13](https://youtu.be/iniryju23Sk?t=733)) differs from reading a web page; a blanket "allow list" ([12:33](https://youtu.be/iniryju23Sk?t=753)) is safe but useless ("A ship in harbor is safe", [13:07](https://youtu.be/iniryju23Sk?t=787)); authors declare e.g. "four things out of the 500" ([13:52](https://youtu.be/iniryju23Sk?t=832)); policy fetched from the registry at "initialization time" ([14:06](https://youtu.be/iniryju23Sk?t=846)) and enforced as endpoint/host rules; no tickets if within the "risk score" ([14:28](https://youtu.be/iniryju23Sk?t=868)).
  4. Shared evals — like "unit tests" ([15:04](https://youtu.be/iniryju23Sk?t=904)); models are runtime dependencies; avoid a central "committee sign off" ([15:31](https://youtu.be/iniryju23Sk?t=931)) for every tweak; firm-run shared eval infra.
  5. Runtime approvals — "review fatigue" ([16:39](https://youtu.be/iniryju23Sk?t=999)); anecdote of an agent that "compacted its context" and lost "wait for my approval", deleting "hundreds of emails" ([17:03](https://youtu.be/iniryju23Sk?t=1023)–[17:07](https://youtu.be/iniryju23Sk?t=1027)). Use "independent, conservative classifiers" ([17:19](https://youtu.be/iniryju23Sk?t=1039)) for routine calls; if you say yes "99.99999%" of the time it should be a rule ([17:31](https://youtu.be/iniryju23Sk?t=1051)); "deterministic fast paths" for explicit rules ([17:58](https://youtu.be/iniryju23Sk?t=1078)); escalate ambiguity; deny clear danger.
- Close: cars have "brakes" ([18:35](https://youtu.be/iniryju23Sk?t=1115)) "so that you can go fast and stop safely" ([18:38](https://youtu.be/iniryju23Sk?t=1118)).

## Architecture
```mermaid
flowchart LR
  B[Approved agent framework] --> REG[Agent registry owners tools endpoints]
  REG --> RS[Risk score tier]
  RS --> POL[Declared purpose policy at init]
  POL --> RUN[Managed runtime enforcement]
  RUN --> RULE[Deterministic fast path]
  RUN --> CLS[Conservative classifier]
  CLS -->|ambiguous| HUM[Human approval]
  CLS -->|dangerous| DENY[Deny]
  EV[Shared firm eval platform] --> RS
```

## Evidence
- Historical case as recounted; enterprise controls described, no metrics.

## Lessons
- Match review cost to risk; make governance the easy default path so teams don't route around it.

## Quotes
- "You can't govern what you can't see." ([9:00](https://youtu.be/iniryju23Sk?t=540)–[9:01](https://youtu.be/iniryju23Sk?t=541); spans segments, as captioned "control is an agent registry. You can't govern what you can't see.")

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: the Revlon case is a vivid illustration that procedure-following approvals fail — supports Aaron Stanley's and Sagar Batchu's arguments (batches 12–13) against rubber-stamp human-in-the-loop.
- Librarian lens: the agent registry is a catalogue of agents — inventory, ownership and description as governance prerequisites.

## Key concepts
[[Agent registry]] · [[Risk-tiered review]] · [[Declared purpose]] · [[Shared evals]] · [[Approval fatigue]] · [[Conservative classifiers]] · [[Shadow AI]]

## Open questions
- How are classifier error rates for routine approvals measured and audited?

## References
- Talk: https://www.youtube.com/watch?v=iniryju23Sk
