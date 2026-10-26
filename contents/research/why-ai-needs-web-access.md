---
title: "Research: Why AI needs web access, latest findings"
note: "[[notes/why-ai-needs-web-access]]"
date_researched: 2026-10-26
tags: [research, web-data, grounding, freshness]
---

# Why AI needs web access: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: blog.cloudflare.com, www.cloudflare.com. Not 200 to my script: www.gartner.com (403); content confirmed via web search, open in a browser before citing.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Cloudflare began blocking AI crawlers by default for new domains and launched 'pay per crawl' in private beta, letting site owners allow, block or charge AI crawlers per request (using HTTP 402). | [Cloudflare press release](https://www.cloudflare.com/press/press-releases/2025/cloudflare-just-changed-how-ai-crawlers-scrape-the-internet-at-large/) | Jul 1, 2025 | The 'web resists machines' problem in the video is now a default setting on a large share of sites. Plan for permissioned access. |
| 2 | Cloudflare's Markdown for Agents converts HTML to Markdown at the edge when a client sends Accept: text/markdown; its example page went from 16,180 HTML tokens to 3,150 Markdown tokens (about 80% fewer). | [Cloudflare Blog, Introducing Markdown for Agents](https://blog.cloudflare.com/markdown-for-agents/) | Feb 2026 | The 'formatted' property is becoming something sites offer directly. |
| 3 | Gartner predicts over 40% of agentic AI projects will be canceled by end of 2027, citing escalating costs, unclear business value or inadequate risk controls. | [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) | Jun 25, 2025 | Bad-data failures are part of the 'risk controls' problem. |

The video's claim that the biggest production failures are about data, not intelligence, is the speaker's view; no study is cited. The 'Markdown for Agents' month is from Cloudflare's changelog dated 2026-02-12.

Back to [[notes/why-ai-needs-web-access]] · [[posts/why-ai-needs-web-access]]
