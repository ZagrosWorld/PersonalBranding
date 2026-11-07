---
title: "The Rise of CaaS: Context-as-a-Service for Agentic AI"
speaker: ["Omer Primor"]
company: Bright Data
date: 2026-08-14
url: https://www.youtube.com/watch?v=Ot4OPrPH4xY
batch: "Agent UX & Missing Layers"
format: talk with informal experiment (~22 min, no Q&A)
tags: [context-as-a-service, web-context-engineering, ai-search, data-decay, build-vs-buy, token-cost, bright-data, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# The Rise of CaaS: Context-as-a-Service for Agentic AI — Omer Primor (Bright Data)

Self-introduced "My name is Om", leads product marketing at Bright Data ([0:20](https://youtu.be/Ot4OPrPH4xY?t=20)); full name per metadata. Caption issues: casts/CAS/Cass = CaaS; "DAS" = DaaS; "LLN" = LLM; "SER" = SERP; "Tavili" = Tavily; "web byq" unclear (Microsoft product, unverified); "cloud" = Claude. Vendor claims — "more than 20,000 teams" ([0:38](https://youtu.be/Ot4OPrPH4xY?t=38)), "more than 70%" of the biggest AI labs ([0:40](https://youtu.be/Ot4OPrPH4xY?t=40)), "50 billion" pages a day ([0:48](https://youtu.be/Ot4OPrPH4xY?t=48)), "20 pabytes" ([0:51](https://youtu.be/Ot4OPrPH4xY?t=51)) — and the Amazon/Microsoft announcements are his statements, unverified. He calls the experiment a test, explicitly not a benchmark. **Coverage:** all 602 available caption segments (0:01–21:59) read; only caption-free stretch ≥10 s is the opening 0:01–0:12; charts not seen (numbers on charts not in captions).

## TL;DR
- Web shifts from data source to "source of context" ([2:08](https://youtu.be/Ot4OPrPH4xY?t=128)) for knowledge agents. "The web is messy" ([2:41](https://youtu.be/Ot4OPrPH4xY?t=161)) and changes; Bright Data's "data decay" analysis ([2:50](https://youtu.be/Ot4OPrPH4xY?t=170)): social < a day; news, finance, retail mostly stale "30 days later" ([3:02](https://youtu.be/Ot4OPrPH4xY?t=182)) — context is an ongoing process.
- Search evolution: Google dominance until "three years ago" ([3:35](https://youtu.be/Ot4OPrPH4xY?t=215)); search inside chatbots; "AI search companies" ([4:32](https://youtu.be/Ot4OPrPH4xY?t=272)) (Exa, Parallel, You.com, Tavily). "blood in the water" ([4:55](https://youtu.be/Ot4OPrPH4xY?t=295)): Amazon index for AgentCore ([5:02](https://youtu.be/Ot4OPrPH4xY?t=302)–[5:12](https://youtu.be/Ot4OPrPH4xY?t=312)), Microsoft repackaging ([5:17](https://youtu.be/Ot4OPrPH4xY?t=317)).
- Search can't answer historical/longitudinal questions; new breed: "context as a" service ([6:36](https://youtu.be/Ot4OPrPH4xY?t=396)) via MCP/CLI/API in e-commerce, travel, finance, HR, real estate; they build "knowledge graphs" ([7:18](https://youtu.be/Ot4OPrPH4xY?t=438)) — "vertical search engines" ([7:30](https://youtu.be/Ot4OPrPH4xY?t=450)). Promo: startup program "up to $20,000" credits ([7:57](https://youtu.be/Ot4OPrPH4xY?t=477)); ZoomInfo's "gtm.ai" ([8:29](https://youtu.be/Ot4OPrPH4xY?t=509)).
- Test: enrich a company across "25 different fields" ([10:16](https://youtu.be/Ot4OPrPH4xY?t=616)) with an "Opus 4.8" agent loop ([10:32](https://youtu.be/Ot4OPrPH4xY?t=632)), run "100 times" on event sponsors ([10:53](https://youtu.be/Ot4OPrPH4xY?t=653)). Coverage converged; two CaaS lagged (limited to fields they hold); "Native" = Claude's own search ([11:26](https://youtu.be/Ot4OPrPH4xY?t=686)). Cost: similar output but search needs token burn to structure; one CaaS "by far the most expensive" ([13:02](https://youtu.be/Ot4OPrPH4xY?t=782)); a cheap low-quality niche "longtail" ([13:26](https://youtu.be/Ot4OPrPH4xY?t=806)). Charts show "cost per one" record ([13:58](https://youtu.be/Ot4OPrPH4xY?t=838)).
- Scale: "a million" ([14:05](https://youtu.be/Ot4OPrPH4xY?t=845)) means query frequency; repeated queries cost the same; teams cut corners — "renting context" ([15:41](https://youtu.be/Ot4OPrPH4xY?t=941)).
- Build-your-own: Google to find source URLs, two scrapers via "scraper studio" ([17:02](https://youtu.be/Ot4OPrPH4xY?t=1022)) with "self-healing" ([17:11](https://youtu.be/Ot4OPrPH4xY?t=1031)), heuristics merge — "100 companies. Zero AI cost" ([17:26](https://youtu.be/Ot4OPrPH4xY?t=1046)); source data already structured as entities. Setup priced at "$5,000" ([18:46](https://youtu.be/Ot4OPrPH4xY?t=1126)) → "tipping point" ([18:49](https://youtu.be/Ot4OPrPH4xY?t=1129)) "just over 15,000" queries ([19:03](https://youtu.be/Ot4OPrPH4xY?t=1143)) (varies by case); later retrievals ~free.
- Conclusion: AI search/CaaS for ad hoc; frequency drives cost; "owned context compounds while rented decays" ([21:34](https://youtu.be/Ot4OPrPH4xY?t=1294)–[21:37](https://youtu.be/Ot4OPrPH4xY?t=1297)).

## Architecture
```mermaid
flowchart LR
  Q[Agent enrichment task] --> S[AI search, rented]
  Q --> C[CaaS vertical graphs, rented]
  Q --> O[Owned store from scrapers]
  S -->|token burn per query| R[Structured record]
  C -->|vendor fee per query| R
  O -->|upfront setup, near free retrieval| R
```

## Evidence
- One-day informal experiment by his team; vendor-run, not independent. Exact cost figures were on slides.

## Lessons
- Model cost by query frequency; consider owning context past a break-even point.

## Quotes
- "renting context" ([15:41](https://youtu.be/Ot4OPrPH4xY?t=941))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Librarian lens: owned vs rented context mirrors owning collections vs licensing databases — a very familiar library budget trade-off.
- Caution: build-your-own here relies on the vendor's scraping products; site terms not discussed.

## Key concepts
[[Context as a service]] · [[Web context engineering]] · [[AI search]] · [[Data decay]] · [[Build vs buy]] · [[Knowledge graphs]] · [[Token cost]]

## Open questions
- How do freshness costs of owned context compare once decay is included?

## References
- Talk: https://www.youtube.com/watch?v=Ot4OPrPH4xY
