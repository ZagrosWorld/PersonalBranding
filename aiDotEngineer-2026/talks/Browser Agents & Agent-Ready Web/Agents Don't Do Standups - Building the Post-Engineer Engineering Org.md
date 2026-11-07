---
title: "Agents Don't Do Standups: Building the Post-Engineer Engineering Org"
speaker: ["Mike Spitz"]
company: PFF
date: 2026-05-15
url: https://www.youtube.com/watch?v=VMemhtlsoNk
batch: "Browser Agents & Agent-Ready Web"
format: case-study talk (~17.5 min, solo, slides)
tags: [software-factory, agentic-sdlc, spec-driven-development, lightweight-design-docs, process-removal, qa-agents, team-adoption]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Agents Don't Do Standups: Building the Post-Engineer Engineering Org — Mike Spitz (PFF)

The speaker doesn't state his name or role in the captions. Both the name and the company come from the metadata.

He describes his own actions, such as experimenting personally from November and scaling to 20 engineers, so he appears to lead engineering. That is an inference.

Coverage: all 502 caption segments, 0:07–17:35, read end to end. No source gaps.

Caption artifacts:
- The topic is captioned as "the host engineering org" ([0:07](https://youtu.be/VMemhtlsoNk?t=7)). It matches the post-engineer title.
- "Cloud Ops coming out" ([1:28](https://youtu.be/VMemhtlsoNk?t=88)) and "cloud code" are probably Claude Opus and Claude Code (inference).
- He says he didn't demo any features, and points to a QR code instead ([17:20](https://youtu.be/VMemhtlsoNk?t=1040)–[17:26](https://youtu.be/VMemhtlsoNk?t=1046)).

## TL;DR
- **Context:**
  - PFF is "a sports data company" ([0:30](https://youtu.be/VMemhtlsoNk?t=30)). It serves NFL and NCAA teams and also has a consumer arm for fantasy football, betting and mock drafts.
  - Engineering is fully distributed (India, Spain, the US) ([0:55](https://youtu.be/VMemhtlsoNk?t=55)).
  - Scale: 100 million page views and 9 million drafts a year ([1:03](https://youtu.be/VMemhtlsoNk?t=63)–[1:07](https://youtu.be/VMemhtlsoNk?t=67)).
  - About 200 employees, around 20 of them engineers, and they were falling behind competitors ([1:16](https://youtu.be/VMemhtlsoNk?t=76)).
- **Case study, January–March:**
  - He experimented personally from November ([1:32](https://youtu.be/VMemhtlsoNk?t=92)), then gave the work to two engineers: the strongest front-end and one of the strongest full-stack.
  - The question shifted from how to make engineers output more to how to make the agents quicker.
- **Results (speaker claims):**
  - **25×** more deploys ([2:31](https://youtu.be/VMemhtlsoNk?t=151)–[2:48](https://youtu.be/VMemhtlsoNk?t=168)): the pair deployed 5 times a day, while a ~10-engineer team deployed about once every five days. Caveat ([2:52](https://youtu.be/VMemhtlsoNk?t=172)): smaller teams are always faster. The pair still had to coordinate with the big team.
  - **10× output** ([3:32](https://youtu.be/VMemhtlsoNk?t=212)), measured by blending ticket count with code complexity rather than PRs or lines of code.
  - The features were done in under "two months" against an earlier estimate of four months ([3:40](https://youtu.be/VMemhtlsoNk?t=220)–[3:46](https://youtu.be/VMemhtlsoNk?t=226)). One engineer was unblocked in under a month, while the old way had both blocked for "three months" ([4:02](https://youtu.be/VMemhtlsoNk?t=242)), so the gains compound.
  - Customer quality score was **8.6/10** in "statistically significant surveys" ([4:30](https://youtu.be/VMemhtlsoNk?t=270)–[4:38](https://youtu.be/VMemhtlsoNk?t=278)), against about 7–7.5 before AI ([4:45](https://youtu.be/VMemhtlsoNk?t=285)).
- **"Scrum did not survive"** ([4:54](https://youtu.be/VMemhtlsoNk?t=294)):
  - No project manager and no "games of telephone".
  - Instead, huddles every other day (30–60 min) with engineering, product and design, and MVPs shipped to production fast for feedback ([5:32](https://youtu.be/VMemhtlsoNk?t=332)).
- **Development flow:**
  - The agent interviews them to produce a spec ([6:05](https://youtu.be/VMemhtlsoNk?t=365)), and they give feedback on it.
  - A skill writes a **lightweight design document (LDD)** modelled on past LDDs ([6:10](https://youtu.be/VMemhtlsoNk?t=370)). It goes out for feedback.
  - Tickets and PRs are then created automatically, with non-blocking tickets and any blocking ones flagged.
- **Ceremonies replaced:**
  - Sprint planning and estimation are gone ([6:51](https://youtu.be/VMemhtlsoNk?t=411)). He expects to estimate token spend "once the subsidization" of tokens ends ([7:06](https://youtu.be/VMemhtlsoNk?t=426)).
  - Standups are gone because tickets are "auto updated" from PR status ([7:20](https://youtu.be/VMemhtlsoNk?t=440)).
  - Refinement now happens in the spec and LDD.
  - Retrospectives are replaced by customer surveys, deployment frequency and immediate flagging of issues ([7:55](https://youtu.be/VMemhtlsoNk?t=475)).
- **How to start:**
  - Pick the go-to engineers.
  - "go slowly" with a phased rollout ([8:48](https://youtu.be/VMemhtlsoNk?t=528)).
  - Experiment on non-critical systems ([9:03](https://youtu.be/VMemhtlsoNk?t=543)), as he did, before the site with 100M page views.
  - "not everyone can drive a sports car" ([9:27](https://youtu.be/VMemhtlsoNk?t=567)). Curious engineers thrive ([9:48](https://youtu.be/VMemhtlsoNk?t=588)); engineers who need prescriptive specs will struggle.
- **Engineering practices:**
  - Verifiable, deterministic tasks such as feature flags for trunk-based development ([10:28](https://youtu.be/VMemhtlsoNk?t=628)).
  - **Agentic code review** ([10:43](https://youtu.be/VMemhtlsoNk?t=643)) only for the nitpicks engineers hate getting: naming and style. Humans keep system design.
  - Product and brand feel: avoid apps that feel generic, "created by a cloud code" ([11:38](https://youtu.be/VMemhtlsoNk?t=698)).
- **Treat the SDLC as a factory** ([12:11](https://youtu.be/VMemhtlsoNk?t=731)–[12:18](https://youtu.be/VMemhtlsoNk?t=738)):
  - Break it into composable skills: branch names, feature flags, API patterns.
  - Be wary of "other people's skills" whose opinions clash with yours ([12:45](https://youtu.be/VMemhtlsoNk?t=765)).
  - The QA flow: merge → staging deploy → a QA agent checks the tickets' acceptance criteria and flags failures ([13:23](https://youtu.be/VMemhtlsoNk?t=803)).
  - Planned: an agent that creates fix PRs automatically, so agents can "self-heal" ([13:57](https://youtu.be/VMemhtlsoNk?t=837)).
- **Humans are still needed for:**
  - Security, because agents "like to use shortcuts" ([14:18](https://youtu.be/VMemhtlsoNk?t=858)).
  - Product feel.
  - Scale and complexity: a prescriptive LDD prevents a "thousand lines of" over-engineering ([14:36](https://youtu.be/VMemhtlsoNk?t=876)).
- **Advice:**
  - Start with tasks engineers hate, and question every process.
  - Encode patterns in skills (theirs is the service repository pattern, [15:31](https://youtu.be/VMemhtlsoNk?t=931)).
  - Make guardrails fully functional before going autonomous.
  - Don't just hand everyone Claude Code or Codex plus a "hackathon" ([15:56](https://youtu.be/VMemhtlsoNk?t=956)).
  - Small companies have an advantage. Scaling to 100, 1,000 or "10,000 engineers" is hard ([16:32](https://youtu.be/VMemhtlsoNk?t=992)).
  - Being a few months behind can grow to "12 months behind" ([17:03](https://youtu.be/VMemhtlsoNk?t=1023)).

## Architecture
```mermaid
flowchart LR
  IDEA[Idea] --> INT[Agent interviews team: spec]
  INT --> LDD[LDD skill drafts lightweight design doc]
  LDD --> FB[Engineer feedback]
  FB --> TIX[Auto-created non-blocking tickets]
  TIX --> PR[Agent PRs and agentic style review]
  PR --> MERGE[Merge then staging deploy]
  MERGE --> QA[QA agent checks acceptance criteria]
  QA -->|fail, planned| FIX[Auto fix PRs]
  FIX --> PR
  QA -->|pass| PROD[Production MVP]
  PROD --> SURV[Customer surveys and deploy metrics]
```

## Evidence
These are self-reported case-study metrics. The comparison team size differs, which he acknowledges. the 10× output figure uses an internal blended metric, and no survey sample size is given.

## Lessons
- Remove ceremonies whose purpose has gone, and keep fast cross-functional huddles.
- The spec and LDD are where humans add the most leverage.
- Use agents for review nitpicks, and humans for design.

## Quotes
- "Scrum did not survive." ([4:54](https://youtu.be/VMemhtlsoNk?t=294))
- "not everyone can drive a sports car" ([9:27](https://youtu.be/VMemhtlsoNk?t=567))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** a small team let agents do the paperwork and coding steps, and kept humans for deciding what to build and checking quality.
- **Practitioner:** the LDD skill trained on past LDDs is a concrete consistency mechanism, and so is PR-status-driven ticketing.
- **Software factory:** this is the most complete factory walkthrough in this batch: spec → LDD → tickets → PR → QA agent → self-heal.
- **Caveat for the brand:** the 25× and 10× figures come from a two-person pilot. Quote them with the small-team caveat.

## Key concepts
[[Software factory]] · [[Lightweight design documents]] · [[Spec-driven development]] · [[QA agents]] · [[Agentic code review]] · [[Agent skills]]

## Open questions
- How big was the survey sample, and what is the definition of "code complexity"?

## References
- Talk: https://www.youtube.com/watch?v=VMemhtlsoNk
