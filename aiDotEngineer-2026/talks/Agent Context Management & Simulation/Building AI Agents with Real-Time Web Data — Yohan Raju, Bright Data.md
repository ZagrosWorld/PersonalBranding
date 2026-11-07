---
title: "Building AI Agents with Real-Time Web Data"
speaker: ["Yohan Raju"]
company: Bright Data
date: 2026-10-11
url: https://www.youtube.com/watch?v=IK8cC4FScps
batch: "Agent Context Management & Simulation"
format: "talk plus live notebook demo (~27 min, one audience question)"
tags: [web-scraping, mcp, real-time-data, anti-bot, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# Building AI Agents with Real-Time Web Data — Yohan Raju (Bright Data)

Metadata gives Yohan Raju. The captions give "Johan Raju" ([0:15](https://youtu.be/IK8cC4FScps?t=15)), solutions architect, about six years at the company. This is a vendor talk.
- **Coverage:** all 653 available caption segments read (0:13–27:26).
- **Caption gaps (cause unknown, not audio-checked):**
  - Four caption-free stretches during the live demo and question: 21:04–21:32, 22:10–22:34, 23:21–23:46 and 23:48–24:05.
  - One at the end, 27:10–27:26, after the music marker.
  - The audience question itself is not captioned. Only the speaker's restatement is ([24:05](https://youtu.be/IK8cC4FScps?t=1445)).

## TL;DR
- **Company claims:** the "largest residential IP network" ([0:30](https://youtu.be/IK8cC4FScps?t=30)); petabytes of data per month, "only second to Google" ([0:42](https://youtu.be/IK8cC4FScps?t=42)). Unverified.
- **The traditional scraping pain:**
  - Building one scraper takes "3 to 5" days ([2:53](https://youtu.be/IK8cC4FScps?t=173)). Scaling to "a thousand sites" ([3:11](https://youtu.be/IK8cC4FScps?t=191)) means constant selector breakage, backfills and SLA risk.
  - Anti-bot defenses (Cloudflare, Akamai) require residential IPs, real browsers and human-like behavior.
- **Pipeline:** trigger (cron or config) → proxy/unlocker → parse and validate (e.g. is price returned "90% of the time", [8:43](https://youtu.be/IK8cC4FScps?t=523)) → dedupe and enrich via "medallion" bronze/silver ([9:28](https://youtu.be/IK8cC4FScps?t=568)) → database.
- Agents can discover sites and build or repair scrapers.
- **Sync vs async:** questions needing fresh data go to the live web, others use pretrained/RAG data. Cache repeated answers like the weather.
  - Many sites block "Claudebot and GPTbot" in robots.txt ([12:50](https://youtu.be/IK8cC4FScps?t=770)). He presents this as Bright Data's opening; whether bypassing robots.txt is appropriate is not addressed.
- **Web MCP:** "60 plus" tools ([23:08](https://youtu.be/IK8cC4FScps?t=1388)): search, markdown/HTML scraping, site-specific APIs, browser automation.
  - Social-follower lookup anecdote ([14:37](https://youtu.be/IK8cC4FScps?t=877)).
  - Video comparing Claude with and without the MCP on a "glass door" URL ([15:55](https://youtu.be/IK8cC4FScps?t=955)): blocked without, content retrieved with.
- **Use case:** continuous, structured, historical job data for "resume matching" ([17:17](https://youtu.be/IK8cC4FScps?t=1037)).
- **Demo (Colab, Bright Data token plus "Gemini API key", [19:35](https://youtu.be/IK8cC4FScps?t=1175)):** fetch an Amazon product (a "Tumblr" cup, [20:17](https://youtu.be/IK8cC4FScps?t=1217), later the Stanley Quencher), run a Reddit keyword search, then have an LLM give a buy/no-buy verdict.
  - Reddit snippets included "embarrassing" ([25:55](https://youtu.be/IK8cC4FScps?t=1555)) and "obsessed". Verdict: buy, citing a "discount" ([26:07](https://youtu.be/IK8cC4FScps?t=1567)) and low stock.

## Architecture
```mermaid
flowchart LR
  TR[Trigger cron or config] --> PX[Proxy and unlocker layer]
  PX --> PA[Parse and validate rules]
  PA --> IN[Dedupe enrich bronze silver]
  IN --> DB[Database]
  AG[LLM agent] --> MCP[Web MCP 60 plus tools]
  MCP --> PX
```

## Evidence
- The demo ran live, and a single example verdict is not an evaluation. Scale and blocking claims are vendor claims.

## Lessons
- Put validation rules in the pipeline. Decide per query whether live web data is needed. Cache answers that repeat.

## Quotes
- "only second to Google" ([0:42](https://youtu.be/IK8cC4FScps?t=42))

## Q&A
- Restated question ([24:05](https://youtu.be/IK8cC4FScps?t=1445)): why can Bright Data scrape what bots can't? Answer: proxy infrastructure scale, plus approaches that change over time to avoid triggering blocks.

## Our analysis: layered context for Mahdi
- **Reliable AI:** data-validation rules (field presence rates) are transferable reliability practice.
- **Trust:** the talk doesn't discuss the ethics and legality of anti-bot circumvention and robots.txt, which matters for brand positioning.

## Key concepts (prospective pages)
[[Real-time web data]] · [[Web scraping pipelines]] · [[Anti-bot]] · [[Data validation rules]]

## Open questions
- How is compliance with site terms handled?

## References
- Talk: https://www.youtube.com/watch?v=IK8cC4FScps
