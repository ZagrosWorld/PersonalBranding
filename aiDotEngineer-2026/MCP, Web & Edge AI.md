---
tags: [mcp, agentic-web, webmcp, headless, scraping, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 74
parent: MCP & Tool Integration
videos: 11
notebook: 98edf706-369e-4578-ab6e-0d5e92ec42ea
updated: 2026-11-04
---

# MCP, Web & Edge AI

## TL;DR
- **The web goes agent-ready:** llm.txt, llm-full.txt and **WebMCP**, which exposes front-end actions such as "add to cart" as MCP tools.
- **Agents rarely find llm.txt on their own.** Test empirically with agent harnesses (Aura's Journey).
- **Interactions API and Managed Agents** unify multimodal generation under server-side state (Google).
- **Self-healing scraping pipelines** via Bright Data MCP (66 tools, 150M+ IPs, human-like browsing).
- **Private inference:** offload PII/OCR work to self-hosted GPU clusters via MCP (Superlinked).
- **Dashboards are dead:** agent users judge on goal completion. Go bigger and drop developer dogma.
- 8 of 11 talks covered (6 inferred), 3 skipped.

## Key ideas

### 1. Agent-ready web
Headless, API-first, WebMCP. Related: [[MCP Apps & Generative UI]].

### 2. Stateful model APIs
Interaction IDs chain image → video. Related: [[Gemini Multimodal & On-Device]].

### 3. Data pipelines
Scrapers that maintain themselves.

### 4. Private offload
A 3-tier MCP setup with GPU workers. Related: [[Inference Engines & KV Cache]].

### 5. Human-in-the-loop governance
Rules flag public API changes before generation. Related: [[AI Code Review]].

```mermaid
flowchart LR
  AG[Agent] -->|llm.txt hint| SITE[Website]
  AG -->|WebMCP tools: add_to_cart| SITE
  AG -->|Bright Data MCP| WEB[Protected sites]
  AG -->|MCP| PRIV[Self-hosted GPU cluster: OCR, PII]
  AG -->|Interactions API| GEM[Gemini: image → video]
```

## Shared themes and disagreements
- **Shared:**
  - Rise of the agentic web.
  - MCP as the universal glue.
  - Static metadata isn't enough.
- **Disagreement: llm.txt.** An essential standard vs. rarely used without pointers.
- **Disagreement: cloud vs. private inference.** Off-the-shelf cloud models vs. self-hosted privacy.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Yuan & Olivia" = Yohan Lasorsa & Olivier Leplus, "Superl" = Superlinked, "SMCP" (sic), "Compose" = Composio, "Aura/journey.ora.ai" (as transcribed).

### [AI Didn’t Kill the Web, It Moved in! — Olivier Leplus (AWS) & Yohan Lasorsa (Microsoft)](https://www.youtube.com/watch?v=XZ0boOjtbNo)
- **Speaker:** not named in the metadata · **Date:** 2026-04-09
- AI across the web app lifecycle, including browser-native AI APIs.
- Coding agents configured with skills.
- llm.txt, llm-full.txt and robots.txt for agent readiness.
- WebMCP exposes front-end actions as tools, with no DOM guessing.
- **Keywords:** WebMCP, llm.txt

### Accelerating AI on Edge ([video](https://www.youtube.com/watch?v=Lm8BLHkxiAo))
- **Speakers:** Chintan Parikh and Weiyi Wang, Google DeepMind · **Date:** 2026-05-05
- Not covered in Gemini's answer (title only).

### [From MCP to Scale: Pipelines That Build Themselves](https://www.youtube.com/watch?v=zTZ0qunQXnM)
- **Speaker:** Rafael Levi, Bright Data · **Date:** 2026-06-07
- Match inferred (Gemini §1).
- 150M+ IPs, unblocking, remote browsers.
- MCP gives 66 tools, including curl with parsing and CAPTCHA solving.
- Self-healing scrapers for real estate and e-commerce.
- Human-like mouse and typing patterns.
- **Keywords:** Bright Data, self-healing

### [Everything we knew about software has changed](https://www.youtube.com/watch?v=xUnRQ9vLXxo)
- **Speaker:** Theo Browne, @t3dotgg ​ · **Date:** 2026-07-08
- Match inferred (Gemini §2).
- Models improve faster than developers adapt; go bigger.
- Challenges dogmas (committing env files, language identity).
- PR triage as a markdown file on a daily cron.
- Let users and agents build missing features (Slack as an accidental platform).
- **Keywords:** dogma, go bigger

### Your Moat Is Your Data Model ([video](https://www.youtube.com/watch?v=jt1Pbr_n6oU))
- **Speaker:** Mike Phipps, Gates Foundation · **Date:** 2026-07-22
- Not covered in Gemini's answer (title only).

### MCP Tasks (async): Why Aren't Any Agents Supporting Them? ([video](https://www.youtube.com/watch?v=s4r6nk5WsZw))
- **Speaker:** Cornelia Davis, Temporal · **Date:** 2026-08-02
- Not covered in Gemini's answer (title only).

### [Rebuilding the web for agents](https://www.youtube.com/watch?v=waI44NP1abk)
- **Speaker:** Liad Yosef, MCP Apps · **Date:** 2026-09-16
- Match inferred (Gemini §5).
- Younger users skip search for chat.
- Headless, API-first enterprises.
- 50% of sites publish llm.txt, but agents rarely discover it.
- Aura's Journey visualizes agent paths on any site.
- **Keywords:** agent readiness, testing

### [An Interaction Is All You Need](https://www.youtube.com/watch?v=8aVbXXvJUY4)
- **Speaker:** Ivan Leo, Google DeepMind · **Date:** 2026-10-03
- From single-turn prompts to deep research.
- Interactions API and Managed Agents with server-side state.
- Nano Banana images chained into video via interaction IDs.
- Flatter client responses.
- **Keywords:** Interactions API

### [Dashboards Are Dead](https://www.youtube.com/watch?v=YiFqcu9YA38)
- **Speaker:** Sarah Simionescu, Composio · **Date:** 2026-10-04
- Match inferred (Gemini §7).
- Dashboard fatigue (Datadog).
- Clients ask for agent access, not GUIs.
- Products for non-human users judged on goal completion.
- **Keywords:** agent-first products

### [Turning My Obsidian Vault Into a Local AI Engineer](https://www.youtube.com/watch?v=Ndp5VaqFrl0)
- **Speaker:** Filip Makraduli, Superlinked · **Date:** 2026-10-11
- Match inferred (Gemini §6).
- Private, cheap document processing (PII, OCR).
- An open-source inference engine offloads work from Claude Code to a VPC.
- 3 tiers: MCP host → server → GPU workers.
- Hot-swap models; Helm/K8s/Terraform.
- **Keywords:** private inference, MCP

### [Why a One-Line Change Can Break Your Whole Stack](https://www.youtube.com/watch?v=YqxpPI7YUjE)
- **Speaker:** Cole Gannaway, Qodo · **Date:** 2026-10-29
- Match inferred (Gemini §8; low confidence).
- Bring humans back into AI software factories.
- MCP rules flag public API changes and deprecations before generation.
- **Keywords:** governance, code intelligence

## Glossary
| Term | Definition |
|---|---|
| WebMCP | Web app exposing UI actions as MCP tools |
| llm.txt | Site summary file for LLMs |
| Headless | API-first, no required GUI |
| Interactions API | Stateful Gemini multimodal API |
| Self-healing pipeline | Scraper that repairs itself |

## Background and context
- Web scraping is data extraction from websites, typically automated with a bot or web crawler ([source](https://en.wikipedia.org/wiki/Web_scraping)).

## References
- Videos linked above (11).
- https://en.wikipedia.org/wiki/Web_scraping
- Gemini notebook `98edf706-369e-4578-ab6e-0d5e92ec42ea` (Nabat account)
- Index: [[README]]
