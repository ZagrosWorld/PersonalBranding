---
title: "How Google DeepMind Runs Agents at Scale"
speaker: [KP Sawhney, Ian Ballantyne]
company: Google DeepMind
date: 2026-05-24
url: https://www.youtube.com/watch?v=7gujZrJ9L5I
batch: "Agents at Scale (Google & Edge)"
format: talk + workshop (~25 min transcript)
tags: [antigravity, quotas, skills, sprawl, model-mixing, gemma, mock-tpu, sre]
transcript: youtube-transcript-api (628 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# How Google DeepMind Runs Agents at Scale — KP Sawhney & Ian Ballantyne

## TL;DR
Inside DeepMind, the hard part of agents at scale is **quota and compute**, not prompts. Agents are token-hungry. DeepMind staff "have worse limits than you do because obviously we prioritize customers and not ourselves".

Their responses:
1. Manage quota per user or team.
2. **Mix models.** Use Gemma 4, "effectively free from a quota perspective" on your own GPUs or TPUs, for routine work. Save frontier Gemini for the hard parts.
3. Test harnesses against **mock TPUs** so evals don't burn real TPU hours.
4. Build a big internal **skill library** with curation, because "there's a risk of skills really sprawling out out of control".

Runaway jobs are caught by people "monitoring these things 24/7". "Oh, they'll tell you."

The tool they use daily is **Antigravity**, which has a full agent manager behind the Visual Studio-style UI.

## Speakers & context
Ian Ballantyne (DevRel) and KP Sawhney (DeepMind AI platform). Only "four or five people" in the room had used Antigravity ([0:58](https://youtu.be/7gujZrJ9L5I?t=58)).

## The problem
- Scaling coding agents across "a gigantic" monorepo ([4:49](https://youtu.be/7gujZrJ9L5I?t=289)).
- Quota: "managing the quota on a on a per user or or per team basis is is really quite um, important" ([8:24](https://youtu.be/7gujZrJ9L5I?t=504)).
- Compute is finite. A power user who starts 100 agents can exhaust a cluster.
- As a skill library grows, duplicate or stale skills pile up.

## Solution architecture
```mermaid
flowchart TB
  Dev[Engineer] --> AG[Antigravity<br/>editor + agent manager]
  AG --> Router{Which model?}
  Router -->|routine / bulk| G4[Gemma 4 on own GPU/TPU<br/>~free quota]
  Router -->|hard reasoning| Gem[Gemini frontier<br/>per-user/team quota]
  AG --> SK[(Curated skill library)]
  AG --> Eval[Eval harness<br/>mock TPUs]
  Gem --> Mon[24/7 SRE monitoring<br/>spikes → 'stop this job']
```

## Implementation details
- **Antigravity agent manager.** "a lot of people know that it's like a Visual Studio style interface, but they don't actually know that it actually has a whole agent manager" ([1:06](https://youtu.be/7gujZrJ9L5I?t=66)). In a demo it took control of a browser game, with "little blue bar around the edge" showing agent control ([6:44](https://youtu.be/7gujZrJ9L5I?t=404)).
- **Skills at Google scale.** "a huge library of of skills that that enable folks to to do their job better … in an organization as large as as Google, um there's a risk of skills really sprawling out out of control" ([6:03](https://youtu.be/7gujZrJ9L5I?t=363)).
- **Progressive disclosure.** The agent sees a one-line description per skill and loads the full skill only when needed. This is set against MCP, which sends every function description up front. *(Gemini-sourced; the phrase is not found verbatim)*
- **Model mixing.** "mixing and matching between models like Gemma 4 which which are effectively free from a quota perspective just using your whatever GPUs or TPUs you have … using the more advanced uh, models for for specific uh, components" ([8:48](https://youtu.be/7gujZrJ9L5I?t=528)).
- **Cheap evals.** "looking into things like mock TPUs so that, you know, you can test the harness itself and and the agentic flow, but not necessarily using up a ton of uh, TPU hours" ([9:24](https://youtu.be/7gujZrJ9L5I?t=564)).

## Numbers
| Metric | Value | Source |
|---|---|---|
| Antigravity users in room | 4–5 | 0:58 |
| SRE monitoring | 24/7 | 12:41 |
| Clicks to keep agent going (demo) | "like a hundred times" | 20:51 |
| ~80 internal skills | *Gemini-sourced, not in transcript* |

## What failed
- **Brute-force quotas.** Ian had to keep clicking "like a hundred times to keep going" because of internal limits (20:51). The pricing models in use today don't fit agent token demand.
- Live workshop configuration issues. *(Gemini-sourced)*

## Lessons
1. Treat **quota as an architecture input** and route by task difficulty.
2. Use open-weights models on your own hardware for bulk agent work.
3. Mock expensive compute when you evaluate harnesses.
4. Curate skills centrally or they will sprawl.
5. Put human supervisors on the agent traces.

## Q&A
- **How do you stop one user from taking the system down?** Quotas, plus people watching: "one of my colleagues once told me he just said, 'Oh, they'll tell you.' And I'm like, 'Who's they?' And yeah, sure enough there's people monitoring these things 24/7" ([12:41](https://youtu.be/7gujZrJ9L5I?t=761)).
- **Limits?** "we have worse limits than you do because obviously we prioritize customers and not ourselves" ([20:51](https://youtu.be/7gujZrJ9L5I?t=1251)).
- **Massively parallel sub-agents?** Several tracks run at once, with humans supervising. Better agent-to-agent communication is future work. *(Gemini-sourced)*

## Verified quotes
> "we have worse limits than you do because obviously we prioritize customers and not ourselves." — 20:51

> "Oh, they'll tell you." And I'm like, "Who's they?" — 12:41

## Tools / people
Antigravity, Gemini CLI, Gemini, Gemma 4, Deep Research, MCP, TPUs (mock), Interactions API.

## Related
[[Building Conversational Agents]] · [[TLMs - Tiny LLMs and Agents on Edge Devices with LiteRT-LM]] · [[Agents Building Agents]]
