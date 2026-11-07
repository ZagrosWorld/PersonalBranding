---
title: "The Missing Layer: Design Taste in AI Agents"
speaker: ["Hassan El Mghari"]
company: Together AI
date: 2026-08-21
url: https://www.youtube.com/watch?v=7GMKdpLsxwU
batch: "Agent UX & Missing Layers"
format: talk with demos (~14 min, no Q&A)
tags: [design-taste, ai-slop, ui-generation, design-skills, prompting, open-models, iteration, together-ai]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# The Missing Layer: Design Taste in AI Agents — Hassan El Mghari (Together AI)

Self-introduced "my name is Hassan", leads developer experience at Together AI ([0:19](https://youtu.be/7GMKdpLsxwU?t=19)); surname per metadata. Caption issues: "agent.mmd" ([10:15](https://youtu.be/7GMKdpLsxwU?t=615)) = AGENTS.md; "Dolingo" ([11:20](https://youtu.be/7GMKdpLsxwU?t=680)) = Duolingo; "codec or cloud code" = Codex/Claude Code; "composer 2.5" ([13:05](https://youtu.be/7GMKdpLsxwU?t=785)) described as an open-source model Cursor post-trained — as captioned, unverified. User counts (85,000, 8,000, 10,000) and model claims are his own. **Coverage:** all 406 available caption segments (0:01–13:50) read; only caption-free stretch ≥10 s is the opening 0:01–0:16; side-by-side visuals not seen.

## TL;DR
- Builds "about 10 apps a year" ([0:44](https://youtu.be/7GMKdpLsxwU?t=44)), some reaching "millions of users" ([0:50](https://youtu.be/7GMKdpLsxwU?t=50)); credits design/UX. Together AI: "an AI native cloud" ([1:05](https://youtu.be/7GMKdpLsxwU?t=65)) — open-model inference, fine-tuning, GPU clusters.
- Apps shown: logo creator "about 85,000" users ([1:48](https://youtu.be/7GMKdpLsxwU?t=108)); "Make Comics" ([1:52](https://youtu.be/7GMKdpLsxwU?t=112)) (printed at the booth); subtitles app "about 8,000" ([2:22](https://youtu.be/7GMKdpLsxwU?t=142)); landing-page variants; cloud agent that opens PRs.
- Problem: AI apps "are kind of slop" ([3:03](https://youtu.be/7GMKdpLsxwU?t=183)); an extra "10 to 20%" effort on UI ([3:14](https://youtu.be/7GMKdpLsxwU?t=194)) is a competitive edge. Tells: purple gradients, italic headers, "scroll to explore" ([3:34](https://youtu.be/7GMKdpLsxwU?t=214)), spaced all-caps pills, gradient logos, emojis.
- Hallmark ([4:13](https://youtu.be/7GMKdpLsxwU?t=253)): a design skill encoding "AI slop gates" ([4:31](https://youtu.be/7GMKdpLsxwU?t=271)) (e.g. no "purple gradient", [4:26](https://youtu.be/7GMKdpLsxwU?t=266)) plus a library of "themes" ([4:41](https://youtu.be/7GMKdpLsxwU?t=281)) as inspiration. Launched "about a month and a half ago" ([5:06](https://youtu.be/7GMKdpLsxwU?t=306)); "a little over 10,000" users ([5:08](https://youtu.be/7GMKdpLsxwU?t=308)). Examples are "one shot" ([5:56](https://youtu.be/7GMKdpLsxwU?t=356)); before/after comparisons on slides.
- Iteration with smaller models: GLM 5.2 "came out two weeks" before ([7:16](https://youtu.be/7GMKdpLsxwU?t=436)); blind comparison vs "Opus 4.8" ([7:30](https://youtu.be/7GMKdpLsxwU?t=450)) — near-indistinguishable, Opus "cost five times as much" ([7:53](https://youtu.be/7GMKdpLsxwU?t=473)) and slower. A one-shot GLM app still had "AI tells" ([8:32](https://youtu.be/7GMKdpLsxwU?t=512)); one or two follow-ups fixed logo, loading states, spacing.
- Takeaways: learn the tells; save preferences in an AGENTS.md ([10:15](https://youtu.be/7GMKdpLsxwU?t=615)–[10:32](https://youtu.be/7GMKdpLsxwU?t=632)); most important — give agents "references and screenshots" ([10:54](https://youtu.be/7GMKdpLsxwU?t=654)) from an "inspiration vault" ([11:03](https://youtu.be/7GMKdpLsxwU?t=663)) (e.g. mix of Duolingo and others, [11:20](https://youtu.be/7GMKdpLsxwU?t=680)); longer prompts via "voice notes" ([11:40](https://youtu.be/7GMKdpLsxwU?t=700)), "two to three paragraphs" ([11:59](https://youtu.be/7GMKdpLsxwU?t=719)); "break things down into steps" ([12:18](https://youtu.be/7GMKdpLsxwU?t=738)); iterate with fast open models (Cursor "composer 2.5", [13:05](https://youtu.be/7GMKdpLsxwU?t=785)); agent output is only the base.

## Architecture
```mermaid
flowchart LR
  REF[Inspiration vault screenshots] --> P[Long specific prompt, voice note]
  HM[Hallmark skill, slop gates, themes] --> AG[Frontier model one shot base]
  P --> AG
  AG --> IT[Iterate with fast open model]
  PREF[AGENTS.md preferences] --> IT
  IT --> APP[Polished app]
```

## Evidence
- Anecdotal user counts and an informal audience poll (four hands); no systematic evaluation.

## Lessons
- Taste can be partly codified as negative patterns plus curated references.

## Quotes
- "references and screenshots" ([10:54](https://youtu.be/7GMKdpLsxwU?t=654))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Librarian lens: an inspiration vault is a curated visual reference collection — exactly a librarian's craft applied to prompting.
- Personal brand: slop tells checklists are a practical, shareable artifact.

## Key concepts
[[Design taste]] · [[AI slop]] · [[Agent skills]] · [[Reference-driven prompting]] · [[AGENTS.md]] · [[Open models]] · [[Iteration loops]]

## Open questions
- Can slop-gate lists stay current as model defaults shift?

## References
- Talk: https://www.youtube.com/watch?v=7GMKdpLsxwU
