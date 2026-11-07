---
title: "What the Best Agents Share"
speaker: [Mardu Swanepoel]
company: Flinn AI
date: 2026-05-26
url: https://www.youtube.com/watch?v=7CrPrHgoEYk
batch: "Parallel & Long-Running Agents"
format: lightning talk (~10 min)
tags: [agent-ux, focus-modes, transparency, personalization, reversibility, cursor, claude-cowork, harvey]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# What the Best Agents Share — Mardu Swanepoel (Flinn AI)

Coverage (audit 2026-11-07): all 277 caption segments, 0:07–10:16, read end to end from the saved JSON.

## TL;DR
Study the best agents deeply ("steal" in Picasso's sense) and copy four patterns:
1. **Focus modes** constrain the action and input space (plan, debug, research).
2. **Transparent execution** shifts the user from delegation to collaboration.
3. **Personalization** optimizes the agent's *speed to understanding*, not just speed to outcome.
4. **Reversibility** bounds the cost of mistakes, so users take on higher-value tasks.

## The problem
"Do anything, ask me anything" agent UIs fail two ways: engineers can't tune quality across an unbounded action space, and "the user doesn't necessarily know what to do to get the best result out of the agent, and they also have very big expectations" ([2:10](https://youtu.be/7CrPrHgoEYk?t=130)).

## The four patterns (solution)
```mermaid
flowchart LR
  U[User intent] --> FM[1. Focus mode<br/>fewer tools, tuned prompt + evals]
  FM --> TE[2. Transparent execution<br/>todo list, context, tool I/O]
  TE -->|early intervention| U
  P[3. Personalization<br/>playbooks, memory, skills, connectors] --> FM
  TE --> R[4. Reversibility<br/>line / file / conversation rollback, parallel runs]
  R -->|bounded downside -> bolder tasks| U
```

| Pattern | What it is | Value claimed | Example in the talk |
|---|---|---|---|
| Focus modes | Put the agent in a mode that "constrain the action and the input space" ([1:39](https://youtu.be/7CrPrHgoEYk?t=99)) | Engineers can drop tools, refine the system prompt and "optimize our e-vals to do really well on this small space"; users get aligned expectations | Cursor plan mode (no code, asks questions) and debug mode (hypothesis-driven, spins up a debug server for logs) ([3:11](https://youtu.be/7CrPrHgoEYk?t=191)) |
| Transparent execution | Make what the agent does, uses and thinks clear | Trust in the output; user can intervene early, "thereby reducing waste" ([4:44](https://youtu.be/7CrPrHgoEYk?t=284)) | Claude Cowork progress/to-do list, context and skills used, tool-call inputs and outputs; Manifold task progress ([5:15](https://youtu.be/7CrPrHgoEYk?t=315)) |
| Personalization | Give the agent the principles and patterns you'd use yourself | Faster "speed to understanding", so it does "the right thing and not just something" ([6:20](https://youtu.be/7CrPrHgoEYk?t=380)) | Harvey playbooks (how a firm reviews a contract) and memory; Claude skills and connectors ([6:50](https://youtu.be/7CrPrHgoEYk?t=410)) |
| Reversibility | User can undo the agent's actions | "binding the cost of our mistakes" makes the ROI call easy, users get bolder ([7:53](https://youtu.be/7CrPrHgoEYk?t=473)) | Cursor accept/reject per line or file, revert to a conversation point, parallel runs across models; Harvey's Word add-in uses native Word tracked changes ([8:24](https://youtu.be/7CrPrHgoEYk?t=504)) |

## Additional source detail (audit)
- **What transparency should show** ([4:11](https://youtu.be/7CrPrHgoEYk?t=251)–[5:00](https://youtu.be/7CrPrHgoEYk?t=300)): not only results but "what did you read, what did you assume, what were the things you actually aren't certain about". His intervention example: if at step two the agent has read Notion docs A and B that you wouldn't have used, you stop it and redirect.
- **Format**: four patterns, each covered as what it is, the value it adds, and how it looks in a real product. Short talk with no Q&A.

## Numbers
Not stated. The talk has no metrics; "four" patterns is the only count.

## What failed / tried first
Not stated directly. The implied anti-pattern: agents that "optimize for speed to outcome, but not speed to understanding" ([5:47](https://youtu.be/7CrPrHgoEYk?t=347)).

## Lessons
- Build a narrow mode first, get evals green there, then widen.
- Show the plan, the context and tool I/O; transparency is a trust and waste-reduction feature, not decoration.
- Encode how *you* would do the task (playbooks, skills, memory).
- Make every action undoable at several granularities; parallel candidates are a form of planned undo.

## Quotes
- "we're trying to achieve here is to shift from uh delegation to collaboration" ([3:42](https://youtu.be/7CrPrHgoEYk?t=222))
- "it's very easy to just generate an output for a user, but if it's not really in line with what the user wants in terms of how they wanted it, it's going to be useless" ([5:47](https://youtu.be/7CrPrHgoEYk?t=347))
- "we're binding the cost of our mistakes" ([7:53](https://youtu.be/7CrPrHgoEYk?t=473))

## Tools and companies
Cursor, Claude Cowork, Manifold, Harvey, Microsoft Word (add-in API), Notion (example), Flinn AI.

## Q&A
None in the recording.

## Layered context for Mahdi
- **Reliable AI:** focus modes = smaller eval surface; reversibility = blast-radius control. Both are reliability levers, not just UX.
- **Software factory:** a factory stage is a focus mode (plan / implement / review), each with its own tools and evals; checkpoints and parallel candidates (as in [[Parallel & Long-Running Agents]]) give reversibility.
- **Personal brand:** a clean framing to reuse: constrain, show, personalize, undo.
- **Founder (health/survival apps):** health advice needs transparency (show sources and assumptions) and personalization via user "playbooks"; anything that writes to records must be reversible.

## Key concepts
[[Focus modes]] · [[Transparent execution]] · [[Speed to understanding]] · [[Reversibility]] · [[Agent playbooks]]

## Open questions
- How to measure "speed to understanding"? (not covered)
- How reversibility works for actions with real-world side effects (payments, emails)? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=7CrPrHgoEYk
