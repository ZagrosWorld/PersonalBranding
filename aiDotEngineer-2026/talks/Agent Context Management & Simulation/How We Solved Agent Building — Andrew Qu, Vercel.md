---
title: "How We Solved Agent Building"
speaker: ["Andrew Qu"]
company: Vercel
date: 2026-09-14
url: https://www.youtube.com/watch?v=9dYcwOkpCE8
batch: "Agent Context Management & Simulation"
format: "talk (~17 min, slides and code screenshots, no Q&A)"
tags: [data-agent, file-system-agent, skills, agent-framework, eve, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# How We Solved Agent Building — Andrew Qu (Vercel)

Speaker and company come from metadata. In the captions he introduces himself as "Andrew", "chief of software" ([0:15](https://youtu.be/9dYcwOkpCE8?t=15)). The captions render Vercel as Verscell or Versel and the AI SDK as "AIDK". The internal agent is "D0" ([4:57](https://youtu.be/9dYcwOkpCE8?t=297)), also captioned "DZero" and "Ezero".
- **Coverage:** all 478 available caption segments read (0:12–17:31). One caption-free stretch at 17:15–17:31, after the sign-off and a music marker; cause unknown, not audio-checked. No Q&A.

## TL;DR
- The AI SDK lets you swap providers by changing "one line" of code ([1:14](https://youtu.be/9dYcwOkpCE8?t=74)). Goal: an "agent on every desk" ([2:08](https://youtu.be/9dYcwOkpCE8?t=128)).
- Use case: the lean data team constantly dropping everything to write queries for marketing and sales.
- **The D0 evolution:**
  1. **v1:** a "huge mega prompt" ([3:41](https://youtu.be/9dYcwOkpCE8?t=221)) with a dump of the "snowflake schema" ([3:54](https://youtu.be/9dYcwOkpCE8?t=234)). He copy-pasted the generated SQL and ran it by hand.
  2. **v2:** chained agents (query, planning, SQL, reporting), each with a "dedicated system prompt" ([5:14](https://youtu.be/9dYcwOkpCE8?t=314)) and scoped tools. Each step only gets the previous agent's summary.
  3. **v3:** one agent managing its own state, "max steps 100" ([6:38](https://youtu.be/9dYcwOkpCE8?t=398)). It can backtrack on errors. Trusted users called it "awful" ([7:17](https://youtu.be/9dYcwOkpCE8?t=437)), even though it was "nailing 30%" of evals ([7:20](https://youtu.be/9dYcwOkpCE8?t=440)).
  4. **v4:** after Opus 4.5 and Claude Code, a "file system agent" ([9:19](https://youtu.be/9dYcwOkpCE8?t=559)). Sandbox plus the semantic layer as files, bash/read/write, and a few Vercel-specific tools. The eval score "basically doubled" ([9:35](https://youtu.be/9dYcwOkpCE8?t=575)).
     - His blog post about it drove "70%" of vercel.com traffic that week ([10:02](https://youtu.be/9dYcwOkpCE8?t=602)).
  5. **Skills:** a recurring job distills recent queries (thousands per day) into skills, "roughly 100" ([10:44](https://youtu.be/9dYcwOkpCE8?t=644)), so runs don't start from nothing.
- **Eve:** like "next.js" but for agents ([12:49](https://youtu.be/9dYcwOkpCE8?t=769)), with framework-defined infrastructure ("pages go to the CDN", [12:26](https://youtu.be/9dYcwOkpCE8?t=746)). You declare skills, tools and channels folders.
  - Released "two weeks ago" ([12:45](https://youtu.be/9dYcwOkpCE8?t=765)).
  - Runtime: durability (Workflows), sandbox, models, connections via "Verscell connect" ([13:42](https://youtu.be/9dYcwOkpCE8?t=822)) with short-lived OIDC tokens. Open-source adapters: Postgres, OpenAI Responses API, Docker.
  - Beta customer "Aura" ([14:18](https://youtu.be/9dYcwOkpCE8?t=858)): fewer steps and better success than off-the-shelf Claude Code (no numbers given).
  - Observability out of the box. Start at "eve.dev" ([15:00](https://youtu.be/9dYcwOkpCE8?t=900)).
- Argument: company-specific knowledge beats well-funded vertical agents. Vercel has "20 roughly" product-market-fit agents ([16:03](https://youtu.be/9dYcwOkpCE8?t=963)), covering marketing retros, contract redlines and data.

## Architecture
```mermaid
flowchart LR
  V1[Mega prompt plus schema] --> V2[Chained specialist agents]
  V2 --> V3[Single agent self managed state]
  V3 --> V4[File system agent in sandbox]
  V4 --> V5[Plus distilled skills folder]
  V5 --> EVE[Eve framework skills tools channels]
  EVE --> RT[Runtime durability sandbox models connections]
```

## Evidence
- "30%" and "doubled" are self-reported internal eval results with no detail on the eval. The traffic figure is anecdotal. Vendor talk.

## Lessons
- Prescriptive pipelines lost to minimal tools on a file system. Distilling usage into skills compounds over time.

## Quotes
- "it was awful" ([7:17](https://youtu.be/9dYcwOkpCE8?t=437))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** the progression is a reusable maturity path. The skill-distillation job is a concrete data-flywheel mechanism.
- **Reliable AI:** a 30% eval pass rate did not predict how users judged it. Eval coverage of real questions mattered more.

## Key concepts (prospective pages)
[[File system agents]] · [[Skill distillation]] · [[Framework-defined infrastructure]] · [[Data science agents]]

## Open questions
- What eval set sits behind "doubled"?

## References
- Talk: https://www.youtube.com/watch?v=9dYcwOkpCE8
