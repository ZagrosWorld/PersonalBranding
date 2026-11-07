---
title: "Most of Your Docs Readers Are Now AI Agents"
speaker: ["Hahnbee Lee", "Lincoln Murr"]
company: Mintlify & Coinbase
date: 2026-11-01
url: https://www.youtube.com/watch?v=YX4Z4XqZ9Vo
batch: "Agent Payments & Commerce"
format: fireside chat (~19 min, two speakers interviewing each other, no audience Q&A)
tags: [agent-readable-docs, documentation, apis, mcp, cli, x402, agent-traffic, build-vs-buy]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Most of Your Docs Readers Are Now AI Agents — Hahnbee Lee (Mintlify) & Lincoln Murr (Coinbase)

**Identity:**
- Self-stated: "co-founder and CTO at Mintlify" ([0:21](https://youtu.be/YX4Z4XqZ9Vo?t=21)), captioned "Hamby". Mintlify is a "series B" company ([0:24](https://youtu.be/YX4Z4XqZ9Vo?t=24)).
- Lincoln is "head of AI product at" Coinbase ([0:37](https://youtu.be/YX4Z4XqZ9Vo?t=37)). The surnames are from the metadata.

**Caption problems,** flagged and not corrected:
- "Netlify sites" ([12:28](https://youtu.be/YX4Z4XqZ9Vo?t=748)) is almost certainly Mintlify sites.
- "Menthafy" means Mintlify.
- "cloud agent" means Claude agent.

**Format:** a fireside chat. The speakers' numbers are reported as claims.

**Coverage:** all 582 available caption segments (0:01–18:46) were read. There are no internal gaps of 10 s or more and no slides of substance.

## TL;DR
- **Docs for agents (Hahnbee):**
  - Mintlify was "founded in 2022" ([1:34](https://youtu.be/YX4Z4XqZ9Vo?t=94)), pre-ChatGPT, and started design-led. Agents don't see your design.
  - What matters now: "page size" for the context window ([2:03](https://youtu.be/YX4Z4XqZ9Vo?t=123)) and accuracy. On friction, an agent may brute-force or "just as easily churn" to another product ([2:26](https://youtu.be/YX4Z4XqZ9Vo?t=146)).
  - Automations should keep docs from going "stale" ([3:15](https://youtu.be/YX4Z4XqZ9Vo?t=195)).
- **Coinbase's view (Lincoln):**
  - AI agents and stablecoins arriving together is like phones plus "4G LTE" ([3:47](https://youtu.be/YX4Z4XqZ9Vo?t=227)). It's a chance to be "disintermediated" ([3:53](https://youtu.be/YX4Z4XqZ9Vo?t=233)).
  - The response: make the whole business "accessible via APIs" ([4:29](https://youtu.be/YX4Z4XqZ9Vo?t=269)). Browser use isn't ideal, given auth and security in finance.
  - Analogy: people once said "I would never bank on my phone" ([5:13](https://youtu.be/YX4Z4XqZ9Vo?t=313)).
- **Crypto's role:**
  - x402 is now in a "separate foundation" ([5:48](https://youtu.be/YX4Z4XqZ9Vo?t=348)), co-run by Cloudflare, Stripe, Amex, Mastercard, Visa and others, as he names them.
  - Micropayments down to "1/1000000 of a cent" ([6:21](https://youtu.be/YX4Z4XqZ9Vo?t=381)).
  - He claims "around 100 million" on-chain agentic transactions in the past year ([6:43](https://youtu.be/YX4Z4XqZ9Vo?t=403)), mostly API purchases.
  - **Gift-card analogy** ([7:42](https://youtu.be/YX4Z4XqZ9Vo?t=462)): today every API is like buying a store-specific gift card plus a loyalty signup before shopping. Example: an agent should just pay "the 25 cents" for an image service ([8:18](https://youtu.be/YX4Z4XqZ9Vo?t=498)).
- **API vs MCP vs CLI:** APIs are "the name of the game" ([8:28](https://youtu.be/YX4Z4XqZ9Vo?t=508)) and the "fundamental layer" ([8:54](https://youtu.be/YX4Z4XqZ9Vo?t=534)). MCP adds context and nuance for natural language; a CLI needs a terminal. You need all of them ([8:48](https://youtu.be/YX4Z4XqZ9Vo?t=528)).
- **Future (Lincoln):** financial independence gives long-running autonomy: overnight research on paywalled sources, or hiring a lawyer through a Fiverr-like or "rent a human" service ([10:14](https://youtu.be/YX4Z4XqZ9Vo?t=614)). The "DAO" vision ([10:21](https://youtu.be/YX4Z4XqZ9Vo?t=621)): automation at the core, humans at the edges. This repeats his solo talk f_HwzoYrZ7s.
- **Agent share of docs traffic (Hahnbee):** from about "10%" of viewership at the start of the year ([12:31](https://youtu.be/YX4Z4XqZ9Vo?t=751)) to "closer to like 80%" ([12:37](https://youtu.be/YX4Z4XqZ9Vo?t=757)). Human traffic isn't falling; agent traffic is rising faster than their internal bets. Agents are "really good at bash" ([11:52](https://youtu.be/YX4Z4XqZ9Vo?t=712)), so invest in APIs and CLIs.
- **Human vs AI writing:**
  - Creative or narrative prose needs the "human touch" ([14:29](https://youtu.be/YX4Z4XqZ9Vo?t=869)). She admits to a moment of "AI psychosis" ([15:24](https://youtu.be/YX4Z4XqZ9Vo?t=924)), thinking she could talk only to MCPs, and says you still need to talk to users.
  - Technical writing's gathering step (finding "related PRs", Slack decisions, placement in the corpus, [16:10](https://youtu.be/YX4Z4XqZ9Vo?t=970)) can be automated.
  - Lincoln: product insight from just chatting with an agent "hallucinates" priorities ([16:35](https://youtu.be/YX4Z4XqZ9Vo?t=995)).
- **Common pitfall:** "build versus buy" ([17:08](https://youtu.be/YX4Z4XqZ9Vo?t=1028)). Companies forget maintenance costs ("we built this during a hackathon and nobody" wants to maintain it, [17:59](https://youtu.be/YX4Z4XqZ9Vo?t=1079)). She acknowledges it sounds like a plug.

## Architecture
```mermaid
flowchart LR
  AG[Coding or research agent] -->|reads| DOCS[Docs optimized for page size and accuracy]
  DOCS -->|kept fresh by automation| SRC[PRs, Slack decisions]
  AG -->|calls| API[Product APIs]
  API --> MCP[MCP wrapper with context]
  API --> CLI[CLI wrapper]
  AG -->|x402 pay per call| PAID[Paid APIs and content]
```

## Evidence
- The 10% → 80% figure is Mintlify-internal and unverified. The "100 million" transactions figure is Coinbase's.
- Cross-talk inconsistency: Lincoln's solo talk said hundreds of millions of transactions every 30 days, while here it's about 100M in the past year. We record both as stated.

## Lessons
- Docs are now an agent interface: small pages, accuracy and freshness beat visual design.
- Expose APIs first, then wrap them in MCP and CLI.

## Quotes
- "APIs are the name of the game." ([8:28](https://youtu.be/YX4Z4XqZ9Vo?t=508))

## Q&A
None from the audience. The talk itself is a mutual interview.

## Our analysis: layered context for Mahdi
- **Beginner:** most readers of developer docs are now AI tools, so write for them too.
- **Librarian lens:** this is directly relevant to Mahdi. Agent-ready documentation means structured, small, current and machine-retrievable, which is a cataloguing problem.
- **Reliable AI:** an agent that churns on the first friction point makes docs accuracy a reliability dependency.

## Key concepts
[[Agent-readable documentation]] · [[Agent traffic]] · [[APIs first]] · [[MCP]] · [[CLI for agents]] · [[x402]] · [[Build vs buy]]

## Open questions
- How does Mintlify classify agent vs human views?
- Which Coinbase transaction figure is right for which window?

## References
- Talk: https://www.youtube.com/watch?v=YX4Z4XqZ9Vo
