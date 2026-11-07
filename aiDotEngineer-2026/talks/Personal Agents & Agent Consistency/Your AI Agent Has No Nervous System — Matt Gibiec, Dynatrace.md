---
title: "Your AI Agent Has No Nervous System"
speaker: ["Matt Gibiec"]
company: Dynatrace
date: 2026-10-08
url: https://www.youtube.com/watch?v=YNT7Plf9KIg
batch: "Personal Agents & Agent Consistency"
format: talk (~15 min, slides, product pitch; Q&A offered, none asked in captions)
tags: [observability, production-context, dependency-mapping, sdlc, anomaly-detection, human-in-the-loop, dynatrace]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# Your AI Agent Has No Nervous System — Matt Gibiec (Dynatrace)

Captions render the name "Matt Gibiits"; spelling per metadata. Role as stated: "regional director of solutions" engineering for AI native at Dynatrace ([0:33](https://youtu.be/YNT7Plf9KIg?t=33)). Product name captioned as "Blue Box", "Bluebox" and "Blue Bags"; URL captioned "bluebox.ai" ([14:51](https://youtu.be/YNT7Plf9KIg?t=891)) — unverified. Product pitch; capabilities are claims, not demonstrated. **Coverage:** all 457 available caption segments (0:01–15:34) read; caption-free 0:01–0:18 and 15:17–15:34 (intro and end), cause unknown, audio not checked. Slides not seen.

## TL;DR
- Questions by role: developer — "stuck in a loop with my agent" ([2:12](https://youtu.be/YNT7Plf9KIg?t=132)); humans "change your approach" ([2:36](https://youtu.be/YNT7Plf9KIg?t=156)) but agents don't; team lead — operational issues and "security concerns" ([3:11](https://youtu.be/YNT7Plf9KIg?t=191)); head of engineering — how to "measure value" of agents ([3:52](https://youtu.be/YNT7Plf9KIg?t=232)).
- Quote attributed to his CTO "Bernd" ([4:30](https://youtu.be/YNT7Plf9KIg?t=270)): agents operate at speed "But without sight" ([4:43](https://youtu.be/YNT7Plf9KIg?t=283)). Missing context/permissions leads to "hallucinations" ([5:11](https://youtu.be/YNT7Plf9KIg?t=311)) and automating low-value processes. "context is king" ([6:36](https://youtu.be/YNT7Plf9KIg?t=396)); context is the "connective tissue" ([6:50](https://youtu.be/YNT7Plf9KIg?t=410)) — the nervous system of the title.
- "Blue Box by Dynatrace" ([7:04](https://youtu.be/YNT7Plf9KIg?t=424)): an agent integrated across the SDLC to give coding agents environment context. Scenarios: local tests pass but after merge "three other services are broken" ([7:49](https://youtu.be/YNT7Plf9KIg?t=469)) — bring "production context into your local" testing ([8:26](https://youtu.be/YNT7Plf9KIg?t=506)); detect deviation from "what normal looks like" ([9:41](https://youtu.be/YNT7Plf9KIg?t=581)) using historical load and alert in the IDE; correlate with repo changes — "who pushed it, we know what changed" ([11:15](https://youtu.be/YNT7Plf9KIg?t=675)); remediation aware that even "one line of code" ([11:38](https://youtu.be/YNT7Plf9KIg?t=698)) has downstream effects; brief agents before building — "plan before you prompt" ([12:49](https://youtu.be/YNT7Plf9KIg?t=769)); keep "human in" the loop ([13:28](https://youtu.be/YNT7Plf9KIg?t=808)): observe → detect → suggest fix → human decides.
- Closing: help agents "ship code you trust" ([14:45](https://youtu.be/YNT7Plf9KIg?t=885)); preview signup; "No questions?" ([15:17](https://youtu.be/YNT7Plf9KIg?t=917)).

## Architecture
```mermaid
flowchart LR
  PR[Production telemetry and history] --> BB[Bluebox context agent]
  REPO[Code repository changes] --> BB
  BB --> IDE[Coding agents in IDE]
  BB --> AN[Anomaly vs normal baseline]
  AN --> FX[Suggested fix with dependency context]
  FX --> H[Human decides to ship]
```

## Evidence
- None beyond claims; no demo or metrics.

## Lessons
- Give coding agents dependency maps and production baselines before and after changes.

## Quotes
- "context is king." ([6:36](https://youtu.be/YNT7Plf9KIg?t=396))

## Q&A
Offered with ~5 minutes left; captions show "No questions?" ([15:17](https://youtu.be/YNT7Plf9KIg?t=917)) and an "Mhm"; no question captioned.

## Our analysis: layered context for Mahdi
- Software factories: production-context feedback into dev loops is a recurring theme this batch (see Resolve AI talk).
- Reliable AI: the value-measurement question is raised but not answered.

## Key concepts
[[Production context]] · [[Dependency mapping]] · [[Observability for agents]] · [[Plan before prompt]] · [[Human in the loop]]

## Open questions
- How would agent value be measured, as the speaker asks?

## References
- Talk: https://www.youtube.com/watch?v=YNT7Plf9KIg
