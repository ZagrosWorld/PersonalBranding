---
title: "Research: Securing AI agents, latest findings"
note: "[[notes/secure-agents]]"
date_researched: 2026-10-26
tags: [research, agent-security, mcp, least-privilege]
---

# Securing AI agents: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: genai.owasp.org, newsroom.ibm.com, simonwillison.net, snyk.io.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | IBM and Anthropic announced a partnership on Oct 7, 2025 that included a jointly developed guide to architecting secure enterprise AI agents with MCP, built around an agent development lifecycle. | [IBM Newsroom](https://newsroom.ibm.com/2025-10-07-2025-ibm-and-anthropic-partner-to-advance-enterprise-software-development-with-proven-security-and-governance) | Oct 7, 2025 | The primary source the video walks through. |
| 2 | OWASP GenAI Security Project published a Top 10 for Agentic Applications for 2026, a risk list specific to autonomous, tool-using agents. | [OWASP GenAI Security Project](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Dec 2025 | Use it as the checklist your security review will use. Confirm the item names on the page before quoting. |
| 3 | Simon Willison's 'lethal trifecta': an agent with access to private data, exposure to untrusted content, and the ability to communicate externally can be tricked into exfiltrating data. | [Simon Willison, The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | Jun 16, 2025 | A quick design test: remove one leg of the trifecta per agent. |
| 4 | Snyk's ToxicSkills scan of 3,984 agent skills found 1,467 (36.82%) with at least one security flaw and 534 (13.4%) critical, with 76 confirmed malicious payloads. | [Snyk, ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) | Feb 2026 | The tool supply chain is part of the attack surface the video describes. |

The video's 'RBAC as risk-based access control' is the speaker's own reframing. The Snyk URL is reused from the agent-skills research page; recheck if gen.py reports a non-200 code.

Back to [[notes/secure-agents]] · [[posts/secure-agents]]
