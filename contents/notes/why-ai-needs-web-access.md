---
title: "Note: Why AI needs web access"
source: "[[sources/why-ai-needs-web-access]]"
video: https://www.youtube.com/watch?v=IRtSdLX_Obw
channel: IBM Technology
category: "[[book/chapters/02-giving-models-knowledge]]"
pillars: [demo-vs-production, evals-and-reliability]
tags: [web-data, grounding, freshness, hallucination, knowledge-layer, gigo]
---

# Models are snapshots: agents need a fresh, trusted web data layer

#webdata #grounding #freshness #hallucination #knowledgelayer #gigo

**Chapter:** [[book/chapters/02-giving-models-knowledge]] · **Pillars:** demo vs production, evals and reliability
**Related:** [[notes/rags-evolution]] · [[notes/rag-vs-cag]] · [[notes/five-ai-myths]] · [[research/why-ai-needs-web-access]] · [[posts/why-ai-needs-web-access]]

## Summary
A pre-trained model is a snapshot: its knowledge flatlines on the last day of training while prices, products, laws and news keep changing. Asked about something new, it may hallucinate a convincing answer. A human usually catches that; an agent acts on it, fast and at scale, and passes the error to other agents. The speaker argues the next big gain is not a bigger model but a live knowledge layer fed by web data infrastructure, because direct scraping hits CAPTCHAs, bot blocking and heavy HTML. Trusted web data needs five things: grounded (cited), deep (full pages, not snippets), fresh, formatted (Markdown or JSON, not raw HTML), and timely (low latency).

## Key ideas
- **Models are snapshots;** knowledge freezes at training cutoff.
- **Hallucination here is missing knowledge,** not missing intelligence.
- **Agents fail confidently, at scale, very fast,** and errors cascade across agents (purchasing to marketing to finance).
- **GIGO:** the speaker says the biggest production failures come from bad, stale or made-up data, not model intelligence.
- **Five properties of trusted web data:** grounded, deep, fresh, formatted, timely.
- **Freshness has resolutions:** minutes for prices, hours for news, days for laws. Cache specs; refresh price and stock at inference time.
- **Direct scraping is unreliable:** CAPTCHAs, anti-bot blocks, messy HTML that wastes tokens.
- Note: the video appears to argue for a web data infrastructure vendor category; the speaker is not named.

## Diagrams
```mermaid
flowchart LR
  W[Public web] --> I[Web data infrastructure: unblock, scrape, clean]
  I --> K[Knowledge layer: short-lived context]
  K --> L[LLM / agent at inference]
  L --> U[User or action]
```

```mermaid
mindmap
  root((Trusted web data))
    Grounded: citations
    Deep: full pages
    Fresh: refresh by data type
    Formatted: Markdown/JSON
    Timely: low latency
```

## Notable quotes
- "Stale data can make the LLM confidently wrong." [▶ 10:22](https://www.youtube.com/watch?v=IRtSdLX_Obw&t=622s)

## Mahdi's angle (needs [FILL])
- Which data in your product goes stale fastest, and how do you refresh it? [FILL]
- Have you seen an agent act on outdated data? [FILL: real incident, anonymized]

Source: [[sources/why-ai-needs-web-access]] · Back to [[book/outline]]
