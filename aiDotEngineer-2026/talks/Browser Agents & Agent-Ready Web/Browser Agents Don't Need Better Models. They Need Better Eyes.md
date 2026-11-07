---
title: "Browser Agents Don't Need Better Models. They Need Better Eyes."
speaker: ["Kushan Raj"]
company: Sarvam AI
date: 2026-06-28
url: https://www.youtube.com/watch?v=JnubYCYunk8
batch: "Browser Agents & Agent-Ready Web"
format: short demo talk (~4.5 min, solo, screen recordings)
tags: [browser-agents, page-representation, token-compression, dom, screenshots, action-feedback]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Browser Agents Don't Need Better Models. They Need Better Eyes. — Kushan Raj (Sarvam AI)

He says he worked "as a founding engineer for 2 years" at a company the captions render as "Seraphim" ([0:02](https://youtu.be/JnubYCYunk8?t=2)). The company name (Sarvam AI) comes from the metadata, and the captions don't confirm it.

Coverage: all 144 caption segments, 0:00–4:20, read end to end. **Source structure:** he signs off ("Thank you for watching", [3:19](https://youtu.be/JnubYCYunk8?t=199)), and then the recording continues with the token comparison and the feedback mechanism. It looks like an edited or spliced segment, not a caption gap. The benchmark site is named only as "the browser challenge" in the captions, and one site in the comparison is captioned "AIS" ([3:30](https://youtu.be/JnubYCYunk8?t=210)). The exact sites aren't verified.

## TL;DR
- **Thesis:** "models are pretty smart, but it's the infra around them that sucks" ([0:56](https://youtu.be/JnubYCYunk8?t=56)–[0:58](https://youtu.be/JnubYCYunk8?t=58)). Give the agent a better environment, a compressed page representation plus feedback, and a cheaper model gets faster and more reliable.
- **Benchmark demo:** a 30-step browser challenge. The baseline agent took "maybe 10-20 seconds just to click the start button" ([0:35](https://youtu.be/JnubYCYunk8?t=35)–[0:38](https://youtu.be/JnubYCYunk8?t=38)). His agent is "so much faster" with "a much cheaper model" ([0:50](https://youtu.be/JnubYCYunk8?t=50)–[0:54](https://youtu.be/JnubYCYunk8?t=54)).
- **Real tasks:**
  - Downloading an Aadhaar: Claude got stuck screenshotting and scrolling from 46 s, and "this entire process took 2" minutes. His agent finishes almost immediately ([1:28](https://youtu.be/JnubYCYunk8?t=88)–[1:55](https://youtu.be/JnubYCYunk8?t=115)).
  - A trek booking on a site in a language captioned "Canada" (likely Kannada; inference): Claude was "unable to pick a" date, and his agent fills it in ([2:06](https://youtu.be/JnubYCYunk8?t=126)–[2:30](https://youtu.be/JnubYCYunk8?t=150)).
- **Token comparison** ([3:30](https://youtu.be/JnubYCYunk8?t=210)–[3:45](https://youtu.be/JnubYCYunk8?t=225)): full DOM ~20,000 tokens, one screenshot ~1,100 tokens, his markdown representation ~1,800 tokens. The markdown shows the whole page, while a screenshot shows only one snippet.
- **Feedback** ([3:50](https://youtu.be/JnubYCYunk8?t=230)–[4:10](https://youtu.be/JnubYCYunk8?t=250)): tell the model what newly appeared, what disappeared, what blocking element was removed, and when a click didn't take effect. This works because the system tracks the page end to end.
- **Plans:** possibly open-source it ("not super defensible", [2:46](https://youtu.be/JnubYCYunk8?t=166)–[2:50](https://youtu.be/JnubYCYunk8?t=170)), and offer an API (give it a URL and an intent and it executes), a website or a plugin ([2:52](https://youtu.be/JnubYCYunk8?t=172)–[3:05](https://youtu.be/JnubYCYunk8?t=185)).

## Architecture
```mermaid
flowchart LR
  P[Live web page] --> REP[Compressed markdown page representation]
  P --> SS[Optional screenshot]
  REP --> M[Cheaper LLM plans long action sequence]
  SS --> M
  M --> A[Browser actions]
  A --> P
  P --> FB[Diff feedback: appeared, removed, click failed]
  FB --> M
```

## Evidence quality
These are side-by-side screen recordings narrated by the builder. The token figures are approximate and for one page. There is no benchmark score, no model names for his agent, and no failure cases.

## Lessons
- Representation is a lever: whole-page context in about 1.6× a screenshot's tokens, and about a tenth of the DOM.
- State-diff feedback helps agents recover from failed clicks.

## Quotes
- "models are pretty smart, but it's the infra around them that sucks" ([0:56](https://youtu.be/JnubYCYunk8?t=56))
- "I want to make browser agents faster, cheaper and more reliable" ([3:08](https://youtu.be/JnubYCYunk8?t=188))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** agents see web pages through screenshots or raw HTML. Both are expensive and partial, and a tidy summary of the page works better.
- **Practitioner:** compare with accessibility-tree snapshots (Playwright, browser-use). The novelty here is the full-page markdown plus the change feedback.
- **Reliable AI:** making environment feedback explicit (telling the model a click did not take effect) is a reusable verification pattern.
- **Caveat:** these are the builder's own demos, with no independent evaluation.

## Key concepts
[[Browser agents]] · [[Page representation for agents]] · [[Token compression]] · [[Action feedback loops]] · [[Compounding error]]

## Open questions
- How does it do on the full 30-step challenge? No completion rate was given.

## References
- Talk: https://www.youtube.com/watch?v=JnubYCYunk8
