---
title: "Local Agentic Theory For Mobile Games"
speaker: ["Shafik Quoraishee", "Joanne Song"]
company: The New York Times
date: 2026-07-22
url: https://www.youtube.com/watch?v=418t26CVz-w
batch: "Claude Agent SDK & Production Agents"
format: talk (~18 min, graph track, slides and game demos, no Q&A)
tags: [on-device-ai, game-agents, accessibility, wcag, latency-budgets, constraint-satisfaction]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# Local Agentic Theory For Mobile Games — Shafik Quoraishee & Joanne Song (The New York Times)

Speaker names come from metadata. Captions say "Shafiq" when handing over to Joanne. "Google Seema" is probably DeepMind's SIMA, unverified. **Coverage:** all 506 available caption segments read (0:01–18:01). Caption-free stretches: 0:01–0:12 and 17:45–18:01 (music and applause in the surrounding captions). Cause unknown, not audio-checked. No Q&A.

## TL;DR
- Disclaimers: the puzzles are "made by people" ([0:38](https://youtu.be/418t26CVz-w?t=38)), the games contain no AI, and this is "experimental" work ([1:01](https://youtu.be/418t26CVz-w?t=61)) on solvability and playability.
- History: "Pac-Man" ([2:13](https://youtu.be/418t26CVz-w?t=133)) ghosts are a "finite state machine" ([2:17](https://youtu.be/418t26CVz-w?t=137)); the Alpha series and "EfficientZero" ([5:40](https://youtu.be/418t26CVz-w?t=340)) are sample-efficient RL.
  - The contrast: RL changes the weights, while an agentic system reasons in context with "no reward system to grind out" ([6:47](https://youtu.be/418t26CVz-w?t=407)).
- Why on-device: latency, privacy, it works offline (the "subway" example [4:24](https://youtu.be/418t26CVz-w?t=264)), and personalization.
- Demo: an agentic "Space Invaders" player ([7:08](https://youtu.be/418t26CVz-w?t=428)) with a perceive, predict, decide, act loop on an on-device model.
- Constraints:
  - Space: a "device budget" for weights, state history and render headroom ([8:25](https://youtu.be/418t26CVz-w?t=505)).
  - Time: "60 Hz" ([8:54](https://youtu.be/418t26CVz-w?t=534)) gives a frame every "16 ms" ([8:59](https://youtu.be/418t26CVz-w?t=539)), and the plan must fit or the game janks.
  - Energy: "battery" ([9:18](https://youtu.be/418t26CVz-w?t=558)) and "NPUs" ([9:29](https://youtu.be/418t26CVz-w?t=569)).
  - They are managed together in a constraint graph: time overruns get hard penalties, extra space gets soft ones. Other factors: "gaze" models ([10:30](https://youtu.be/418t26CVz-w?t=630)) and base intelligence, citing the "Arc AGI score" ([10:56](https://youtu.be/418t26CVz-w?t=656)).
- A "mini crosswords" constraint-satisfaction agent ([11:23](https://youtu.be/418t26CVz-w?t=683)) that "backtracks" ([11:39](https://youtu.be/418t26CVz-w?t=699)). Also mentioned: generalist "Google Seema" ([12:06](https://youtu.be/418t26CVz-w?t=726)).
- Accessibility (Joanne):
  - Grounded in WCAG 2.2's "perceivable, operable" ([13:10](https://youtu.be/418t26CVz-w?t=790)), understandable and robust.
  - Crossword pitfalls: "mistaps" ([13:32](https://youtu.be/418t26CVz-w?t=812)), invisible highlights, timers. The draft "WCAG 3.0" ([13:52](https://youtu.be/418t26CVz-w?t=832)) moves to "bronze, silver, and gold" grades ([13:59](https://youtu.be/418t26CVz-w?t=839)).
  - The agent sets dials: "input tolerance" ([14:26](https://youtu.be/418t26CVz-w?t=866)) and step "granularity" ([14:32](https://youtu.be/418t26CVz-w?t=872)). It senses through gaze, "shaky taps" ([15:07](https://youtu.be/418t26CVz-w?t=907)) and "handwriting" recognition ([15:13](https://youtu.be/418t26CVz-w?t=913)).
  - It can fix keyboard focus traps and resize targets live, a "tug-of-war" between challenge and access ([16:13](https://youtu.be/418t26CVz-w?t=973)).
- Future needs: decisions within a "16-ms frame" ([16:54](https://youtu.be/418t26CVz-w?t=1014)), predictive game models, long-term memory, and a "shared game state language" ([17:10](https://youtu.be/418t26CVz-w?t=1030)). Better chips with honest benchmarks: "billions of small local brains" ([17:32](https://youtu.be/418t26CVz-w?t=1052)).

## Architecture
```mermaid
flowchart LR
  S[Game frame and player signals gaze taps] --> P[Perceive]
  P --> PR[Predict]
  PR --> D[Decide within 16 ms]
  D --> A[Act or adjust dials]
  A --> S
  C[Constraint graph space time energy] --> D
```

## Evidence
- Demo videos only, no benchmarks; they themselves call for "honest testing". Accessibility adaptations are presented as designs or simulations, not shipped features.

## Lessons
- Treat latency, memory and energy as explicit budgets for local agents. Accessibility is a continuous scale, not a checkbox.

## Quotes
- "billions of small local brains" ([17:32](https://youtu.be/418t26CVz-w?t=1052))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** hard real-time budgets are a reliability framing rarely seen in agent talks. The accessibility agent that rewrites layouts raises questions of verification and user consent.
- **Library angle:** WCAG-graded adaptive interfaces apply directly to library catalogs and reading tools.

## Key concepts (prospective pages)
[[On-device agents]] · [[Frame-time budget]] · [[Constraint graph]] · [[WCAG 3.0 graded conformance]] · [[Adaptive accessibility agent]] · [[RL vs in-context agents]]

## Open questions
- Which on-device models were used? Has any of this been measured with disabled players?

## References
- Talk: https://www.youtube.com/watch?v=418t26CVz-w
