---
title: "Beyond the Lethal Trifecta: Agentic Commerce on the Open Internet"
speaker: ["David Levine"]
company: Kiduna Club
date: 2026-09-01
url: https://www.youtube.com/watch?v=tE2z8-hqoLY
batch: "Agent Payments & Commerce"
format: talk (~21.5 min, closing session, two brief audience questions)
tags: [lethal-trifecta, prompt-injection, duna, agent-identity, jwt, decision-markets, blockchain, agent-organizations]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Beyond the Lethal Trifecta: Agentic Commerce on the Open Internet — David Levine (Kiduna Club)

**Identity:**
- The name and company are from the metadata. He gives "david@kaduna.club" ([17:19](https://youtu.be/tE2z8-hqoLY?t=1039)), so the captions render the brand as both "Kiduna" ([10:46](https://youtu.be/tE2z8-hqoLY?t=646)) and "Kaduna". His role isn't stated.

**Caption problems,** flagged and not corrected:
- "Open Cloud" ([4:00](https://youtu.be/tE2z8-hqoLY?t=240)) is likely OpenClaw.
- "Simon William Willison" ([5:00](https://youtu.be/tE2z8-hqoLY?t=300)) is Simon Willison.
- "Spark 10" is likely a SPARCstation 10, and "Xerox Park" is Xerox PARC.

**Legal and organizational claims are the speaker's and were not verified:**
- a new West Virginia law in effect "yesterday" ([6:50](https://youtu.be/tE2z8-hqoLY?t=410))
- a registered DUNA with organization number 628407 ([7:17](https://youtu.be/tE2z8-hqoLY?t=437))
- that DUNA profits can't be distributed or the units "would be securities" ([8:47](https://youtu.be/tE2z8-hqoLY?t=527))

We make no legal claims of our own.

**Coverage:** all 491 available caption segments (0:01–21:36) were read. The audience questions are inaudible in the captions ("stand up and yell"). Only the answers are captioned, about 18:30–21:00, which is a real source gap for the questions themselves.

## TL;DR
- **Opening (personal history):** he joined LambdaMOO in November 1993 ([0:49](https://youtu.be/tE2z8-hqoLY?t=49)), at lambda.parc.xerox.com port 8888 ([1:01](https://youtu.be/tE2z8-hqoLY?t=61)), with a 9600 baud modem ([1:11](https://youtu.be/tE2z8-hqoLY?t=71)).
  - The magic was "composability" ([1:44](https://youtu.be/tE2z8-hqoLY?t=104)), all on Pavel Curtis' single machine ([2:16](https://youtu.be/tE2z8-hqoLY?t=136)), as described in Julian Dibbell's *My Tiny Life* ([2:31](https://youtu.be/tE2z8-hqoLY?t=151)).
  - It rested on "four things" ([2:33](https://youtu.be/tE2z8-hqoLY?t=153)): governance, technology, economics and culture.
- **Decline:** from 1995 to 2025, platforms and algorithms, "by their very nature extractive" ([3:19](https://youtu.be/tE2z8-hqoLY?t=199)), crushed internet communities.
- **The lethal trifecta** (term credited to Simon Willison, [5:00](https://youtu.be/tE2z8-hqoLY?t=300)): private data, plus untrusted web content ([5:27](https://youtu.be/tE2z8-hqoLY?t=327)), plus the ability to act.
  - An agent is "incredibly naive" ([4:26](https://youtu.be/tE2z8-hqoLY?t=266)), so prompt injection can convince it the attacker is its principal and exfiltrate data.
  - Agents went mainstream when OpenClaw "blew up" in January 2026 ([3:57](https://youtu.be/tE2z8-hqoLY?t=237)).
  - Enterprises' answer is to keep agents "within the enterprise" ([6:02](https://youtu.be/tE2z8-hqoLY?t=362)) in silos (Slack, Salesforce, Notion), which loses context.
- **His proposal, the DUNA:**
  - "decentralized" unincorporated nonprofit association ([7:54](https://youtu.be/tE2z8-hqoLY?t=474)), a legal form he says was designed by Andreessen Horowitz ([9:36](https://youtu.be/tE2z8-hqoLY?t=576)) for DAOs.
  - Claimed traits: composable, "Permissionless" ([8:13](https://youtu.be/tE2z8-hqoLY?t=493)), accountable, registered, member-governed; it can own assets, sign agreements, raise capital, open bank accounts and hire.
  - He jokes that blockchains, "a solution looking for a problem" ([9:54](https://youtu.be/tE2z8-hqoLY?t=594)), finally found one: "verifying agentic" identity ([10:00](https://youtu.be/tE2z8-hqoLY?t=600)).
- **Model:**
  - Agents are "allies" ([10:40](https://youtu.be/tE2z8-hqoLY?t=640)); organizations are kidunas ([10:46](https://youtu.be/tE2z8-hqoLY?t=646)).
  - Ally setup: inform (vector database, [11:08](https://youtu.be/tE2z8-hqoLY?t=668)), instruct (system prompt), empower (connect accounts), enact (automation, long-horizon goals) and "alignment" ([12:05](https://youtu.be/tE2z8-hqoLY?t=725)).
  - Organizations are built "literally as software" ([12:27](https://youtu.be/tE2z8-hqoLY?t=747)).
- **Resolving the trifecta:** establish identity, authority and boundaries using JWT ([13:49](https://youtu.be/tE2z8-hqoLY?t=829)), which resolve up to a registered organization, "a lot like the domain name system" ([14:08](https://youtu.be/tE2z8-hqoLY?t=848)). Each action has an audit trail on the blockchain.
- **Governance:** "a technology called decision" markets ([15:25](https://youtu.be/tE2z8-hqoLY?t=925)). Members trade "pass and fail" tokens on policies ([15:33](https://youtu.be/tE2z8-hqoLY?t=933)) rather than voting, because LLMs are "goal-oriented" ([15:54](https://youtu.be/tE2z8-hqoLY?t=954)). He says "all this science says you reach much better decisions", with no citation given.
- **Invitation:** early access at kaduna.club ([17:33](https://youtu.be/tE2z8-hqoLY?t=1053)), with builder templates (sales, social, legal agents).

## Q&A (questions inaudible)
- **Answer 1:** the first kiduna is a broad umbrella, so anyone can register an agent under it. Tokens are JWTs you can post anywhere. Adoption could be like SMTP or HTTP convergence ([19:37](https://youtu.be/tE2z8-hqoLY?t=1177)). A public office such as "a secretary of state" ([20:02](https://youtu.be/tE2z8-hqoLY?t=1202)) is a better registry than a consortium of companies.
- **Answer 2:** tokens can be scoped by purpose and access, with different "times to live" ([20:37](https://youtu.be/tE2z8-hqoLY?t=1237)). The claims include a blockchain address for validation before collaborating.

## Architecture
```mermaid
flowchart LR
  ALLY[Ally agent] -->|presents JWT claims| PEER[Other agent or service]
  PEER -->|resolve| ORG[Registered kiduna organization]
  ORG -->|registry| SOS[State registry as claimed]
  ORG --> CHAIN[Blockchain audit trail]
  MEM[Members] -->|pass and fail tokens| DM[Decision market on policies]
  DM --> ORG
```

## Evidence
- There is no demo. The claims are legal, organizational and conceptual.
- Whether JWT-plus-registry actually stops prompt injection is not demonstrated. Identity tells you who is acting, but it doesn't stop a naive agent from following injected content.

## Lessons
- Identity and accountability chains are one part of trifecta mitigation, not a full solution. (This is our analysis; see below.)

## Quotes
- "An agent is incredibly naive." ([4:26](https://youtu.be/tE2z8-hqoLY?t=266))
- "extractive" ([3:19](https://youtu.be/tE2z8-hqoLY?t=199))

## Our analysis: layered context for Mahdi
- **Beginner:** he wants agents to carry an ID badge traceable to a registered organization.
- **Critical view:** Willison's trifecta is about data flow within one agent. Verified identity helps attribution and liability, but untrusted content can still steer an authenticated agent. That gap isn't addressed in the talk.
- **Batch fit:** it pairs with Keycard's lethal-trifecta talk (ws9XcGGPBDk), also in this batch.

## Key concepts
[[Lethal trifecta]] · [[Prompt injection]] · [[DUNA]] · [[Agent identity]] · [[JWT]] · [[Decision markets]] · [[Composability]]

## Open questions
- Is the DUNA registry claim verifiable in public state records?
- How do decision markets avoid capture by well-funded agents?

## References
- Talk: https://www.youtube.com/watch?v=tE2z8-hqoLY
- Lethal trifecta: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ (already cited in the category note)
