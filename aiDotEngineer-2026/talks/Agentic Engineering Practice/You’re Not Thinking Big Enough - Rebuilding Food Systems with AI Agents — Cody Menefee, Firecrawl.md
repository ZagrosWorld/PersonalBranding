---
title: "You're Not Thinking Big Enough: Rebuilding Food Systems with AI Agents"
speaker: ["Cody Menefee"]
company: Firecrawl
date: 2026-09-23
url: https://www.youtube.com/watch?v=ztlXKfPCT3Q
batch: "Agentic Engineering Practice"
format: "talk (~18 min, slides, no Q&A)"
tags: [agriculture, rotational-grazing, multivariate-decisions, knowledge-base, open-hardware, firecrawl]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# You're Not Thinking Big Enough — Cody Menefee (Firecrawl)

He introduces himself as "Cody" ([0:14](https://youtu.be/ztlXKfPCT3Q?t=14)), on the growth team. His surname comes from metadata. The captions render the company as "Firecracker" ([0:37](https://youtu.be/ztlXKfPCT3Q?t=37)), "Fire Crull" and "Fire Corral"; the slide title spells the curly apostrophe "You’re".
- **Coverage:** all 531 available caption segments read (0:01–18:23). Caption-free stretches: 0:01–0:12 and 18:07–18:23, around music markers; cause unknown, not audio-checked. No Q&A.

## TL;DR
- **Humor opener:** "Theo stole my talk" ([0:46](https://youtu.be/ztlXKfPCT3Q?t=46)) about thinking bigger.
- **Topic:** automating "pasture rotation" ([14:46](https://youtu.be/ztlXKfPCT3Q?t=886)) for grass-fed livestock.
  - He self-describes as "the vibe coder" ([1:57](https://youtu.be/ztlXKfPCT3Q?t=117)) with no formal credentials.
  - He raised "10 turkeys" in his backyard ([2:42](https://youtu.be/ztlXKfPCT3Q?t=162)); his "eat me" packaging idea ([3:28](https://youtu.be/ztlXKfPCT3Q?t=208)); farming didn't pay.
- **Call:** stop building "software for people who build" software ([4:12](https://youtu.be/ztlXKfPCT3Q?t=252)).
- **Claims:**
  - "97%" of cows are finished on feedlots ([5:09](https://youtu.be/ztlXKfPCT3Q?t=309)).
  - Labor is the bottleneck for pasture. "rotational grazing" ([5:57](https://youtu.be/ztlXKfPCT3Q?t=357)) means daily paddock moves.
- **GPS collars:** "Halter" ([6:36](https://youtu.be/ztlXKfPCT3Q?t=396)) at a "$2 billion" valuation ([6:40](https://youtu.be/ztlXKfPCT3Q?t=400)) and "No Fence" ([6:43](https://youtu.be/ztlXKfPCT3Q?t=403)) offer virtual fences, but you still need to know where to move the animals.
  - Farmers decide by putting "eyeballs" on the grass ([7:27](https://youtu.be/ztlXKfPCT3Q?t=447)), keeping it in a "juvenile sweet spot" ([8:02](https://youtu.be/ztlXKfPCT3Q?t=482)).
- **Sensing options:**
  - Drone "orthomosaic" maps ([8:32](https://youtu.be/ztlXKfPCT3Q?t=512)): high fidelity, but blocked by regulation on autonomous flight.
  - "Planet" satellites ([9:12](https://youtu.be/ztlXKfPCT3Q?t=552)) at "1 by 1" m resolution ([9:17](https://youtu.be/ztlXKfPCT3Q?t=557)): his favorite, but limited.
  - A "trail cam" with a reference marker ([9:38](https://youtu.be/ztlXKfPCT3Q?t=578)), from a Missouri researcher.
- **Vision:** put an "LLM in the middle" of the loop ([10:05](https://youtu.be/ztlXKfPCT3Q?t=605)).
  - A "multivariate" decision ([10:19](https://youtu.be/ztlXKfPCT3Q?t=619)) over GPS history, drought and grass height, at cow, herd, farm and ecosystem scales.
  - The goal is "more animals on fewer" acres ([11:02](https://youtu.be/ztlXKfPCT3Q?t=662)).
- **Three blockers:**
  1. **Knowledge base:** his open-source "Open Pasture" ([11:26](https://youtu.be/ztlXKfPCT3Q?t=686)). The know-how is locked in "YouTube videos" ([11:34](https://youtu.be/ztlXKfPCT3Q?t=694)) and papers, which he scrapes with Firecrawl.
  2. **Visualization:** "biomass" ([12:36](https://youtu.be/ztlXKfPCT3Q?t=756)) and "biodiversity" ([11:55](https://youtu.be/ztlXKfPCT3Q?t=715)).
  3. **Open collars:** vendors require you "buy their collars" ([13:27](https://youtu.be/ztlXKfPCT3Q?t=807)) and use their software. He calls for open hardware and APIs, citing "John Deere" right-to-repair ([14:12](https://youtu.be/ztlXKfPCT3Q?t=852)).
- **Species stacking:** beyond "ruminants" ([14:31](https://youtu.be/ztlXKfPCT3Q?t=871)). "Pasture Bird" ([14:48](https://youtu.be/ztlXKfPCT3Q?t=888)) moves a mobile coop "every 24 hours" ([15:01](https://youtu.be/ztlXKfPCT3Q?t=901)). Chickens following cattle eat "the parasites" ([15:39](https://youtu.be/ztlXKfPCT3Q?t=939)), reducing medication.
- **Takeaway:** many problems lack "deterministic" solutions ([16:19](https://youtu.be/ztlXKfPCT3Q?t=979)). Let an LLM suggest and a human "confirm or deny" ([16:51](https://youtu.be/ztlXKfPCT3Q?t=1011)).
- **Recruiting:** "we're hiring" ([17:33](https://youtu.be/ztlXKfPCT3Q?t=1053)).

## Architecture
```mermaid
flowchart LR
  KB[Knowledge base Open Pasture scraped videos papers] --> LLM[LLM grazing planner]
  SAT[Satellite drone trail cam biomass] --> LLM
  GPS[Collar GPS history] --> LLM
  WX[Drought rainfall] --> LLM
  LLM --> SUG[Next paddock suggestion]
  SUG --> FAR[Farmer confirm or deny]
  FAR --> COL[Open API collar virtual fence]
```

## Evidence
- A proposal, not a built system. The 97% and $2B figures are cited without sources.

## Lessons
- Keep a human confirm/deny step for non-deterministic, multivariate physical decisions. Open interfaces enable software competition.

## Quotes
- "Theo stole my talk." ([0:46](https://youtu.be/ztlXKfPCT3Q?t=46))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Knowledge gathering:** turning practitioner YouTube channels into a knowledge base mirrors Mahdi's own librarianship pipeline, a natural brand bridge.
- **Reliable AI:** the human confirmation step is the main safety control. No evaluation is discussed.

## Key concepts (prospective pages)
[[Rotational grazing]] · [[Multivariate decision support]] · [[Open hardware APIs]] · [[Practitioner knowledge bases]]

## Open questions
- How would grazing suggestions be validated against outcomes?

## References
- Talk: https://www.youtube.com/watch?v=ztlXKfPCT3Q
