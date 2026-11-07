---
title: "Agents Need Receipts, Not More Tool Calls"
speaker: [Armanas Povilionis]
company: Alithea Bio
date: 2026-07-18
url: https://www.youtube.com/watch?v=Fu45geO3zX8
batch: "Harness Engineering & Agent Surfaces"
format: talk + terminal demo (~19 min)
tags: [verifiable-receipts, agent-commerce, cross-org-collaboration, signed-artifacts, marketplace, agent-budgets, mcp, life-sciences]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Agents Need Receipts, Not More Tool Calls — Armanas Povilionis (Alithea Bio)

The name and company come from the metadata. Captions render them as Armandus and Alifeia / Althea Bio.

Coverage (audit 2026-11-07): all 430 caption segments, 0:00–19:34, read end to end from the saved JSON. A talk with no Q&A.

## TL;DR
- More tools improve only local work. Science, especially life sciences, is collaborative across organizations, so agents need a **verifiable chain of receipts** proving every step for trust, repeatability and collaboration at scale ([1:03](https://youtu.be/Fu45geO3zX8?t=63)).
- Kitchen analogy: tools are better knives for one cook, but science is a Michelin-star restaurant that depends on the supply chain. Future agents get **budgets**, not just tools, to discover services, request data, negotiate terms and pay across organizational boundaries, acting as the "executive chef".
- **Froglet**: an open-source protocol for agents to discover, transact with and get verifiable receipts from external data and service providers. It integrates with payment rails, harnesses, execution environments and transports instead of replacing them.
- One node binary plays several roles (provider, requester, marketplace). Each node generates a key pair, and every artifact is signed in a chain that is valid only if nothing was tampered with. Discovery goes through a marketplace; after that, quote → deal → execution → receipt happens directly in one interaction.
- Demo: a 15-minute trial identity on a remote node, then 7 + 5 = 12 via an add-two-numbers provider; a local Docker node; Claude driving the Froglet MCP to publish a service from a template and invoke it.

## The problem
Cross-organization collaboration "often turns into a bespoke project, enterprise project that can take years and cost millions before any reusable workflow exists" ([5:45](https://youtu.be/Fu45geO3zX8?t=345)). Data, algorithms and compute are siloed across organizations.

## Solution architecture
```mermaid
sequenceDiagram
  participant P as Provider node
  participant MK as Marketplace node
  participant R as Requester node (agent via MCP)
  P->>MK: publish service (signed)
  R->>MK: list services
  MK-->>R: catalog
  R->>P: quote → deal (direct, no third party)
  P->>P: execute in its environment
  P-->>R: result + signed receipt chain
  Note over R,P: every artifact signed with node key pair<br/>chain invalid if any step tampered
```

## Additional source detail (audit)
- **Website** ([6:40](https://youtu.be/Fu45geO3zX8?t=400)–[7:20](https://youtu.be/Fu45geO3zX8?t=440)): froglet.dev is written mostly for agents to read, with human docs alongside. Install locally with one command, or run remotely "just with one prompt".
- **Remote demo** ([11:16](https://youtu.be/Fu45geO3zX8?t=676)–[13:20](https://youtu.be/Fu45geO3zX8?t=800)): check that the trial node is alive, then create a 15-minute token. A provider token for the add-two-numbers service differs, which shows they are different nodes. The payload carries a schema, the target service, the provider and the input (7 and 5). Submitting it returns a deal ID, which is the receipt that a deal happened. A shell `for` loop polls until execution finishes, and the result is 12.
- **Local demo** ([13:30](https://youtu.be/Fu45geO3zX8?t=810)–[15:00](https://youtu.be/Fu45geO3zX8?t=900)): the installer downloads and runs the node in Docker. Two listings share one node ID, so one node acts as provider and consumer at once.
- **Claude via MCP** ([15:00](https://youtu.be/Fu45geO3zX8?t=900)–[17:20](https://youtu.be/Fu45geO3zX8?t=1040)): he confirmed the Froglet MCP was enabled and loosened Claude's permission prompts. He told it to use the MCP only and "Do not install anything", to test whether Claude respects constraints. All steps were sent at once: check status, check provider and runtime health, publish the add-two-numbers template, then discover and invoke it with 5 and 7. Result: 12.
- **Suggested uses** ([17:22](https://youtu.be/Fu45geO3zX8?t=1042)–[17:40](https://youtu.be/Fu45geO3zX8?t=1060)): paid row-by-row database access, or a background GPU that accepts computation requests. These are ideas, not demonstrated.
- **Close**: find resources outside organizational boundaries, execute remotely, get verifiable receipts. The aim is "perpetual science automation".

## Numbers (speaker claims)
- Setup once a resource is exposed: "costs few thousand tokens and takes minutes" ([6:18](https://youtu.be/Fu45geO3zX8?t=378)).
- The trial token lasts 15 minutes. No adoption or performance figures.

## What failed / tried first
Bespoke enterprise integrations (years, millions). Simply adding tools "will not suffice" ([0:31](https://youtu.be/Fu45geO3zX8?t=31)).

## Lessons
- Separate the transaction layer (find, trust, pay, prove) from the tools themselves.
- Standardize the interface, not the stack: nodes don't need the same software.
- Hide negotiation, payment and receipts behind a small MCP surface so they don't fill the LLM context.
- The primary human interface should be an LLM driving the protocol.

## Quotes
- "adding more tools to agents will not suffice" ([0:31](https://youtu.be/Fu45geO3zX8?t=31))
- "we need a way to have a verifiable chain of receipts" ([1:03](https://youtu.be/Fu45geO3zX8?t=63))
- "We're just asking everybody to use the same interface." ([5:14](https://youtu.be/Fu45geO3zX8?t=314))
- "The primary interface for humans should be an LLM." ([9:56](https://youtu.be/Fu45geO3zX8?t=596))

## Tools and companies
Froglet (froglet.dev, open source; a trial node at a try.froglet subdomain as heard), Alithea Bio (immuno-oncology, immunopeptidomics), Claude with MCP, Docker, OpenClaw, NemoClaw (as heard).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** signed receipt chains make cross-party agent work auditable, which goes further than local decision logs ([[The Log Is the Agent - Omnara]]).
- **Software factory:** most relevant once factories buy external compute or data. The add-two-numbers demo doesn't show how real scientific services would be verified.
- **Personal brand:** receipts-not-tools is a memorable framing for agent commerce; compare [[Agent Payments & Commerce]].
- **Founder:** not immediately applicable; worth watching for paid-data access.
- **Caveat:** early protocol, toy demo; the payment rails weren't demonstrated.

## Key concepts
[[Verifiable receipts]] · [[Agent budgets]] · [[Signed artifact chain]] · [[Agent marketplace]] · [[Cross-organization agents]]

## Open questions
- How is the *correctness* of a result verified, as opposed to its provenance? (receipts prove it happened, not that it's right)
- Which payment rails are supported in practice? (not shown)

## References
- Talk: https://www.youtube.com/watch?v=Fu45geO3zX8
- froglet.dev
