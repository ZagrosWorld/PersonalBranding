---
title: "Backtest Your Agent Against Yesterday's Web"
speaker: ["Ryan Ahern"]
company: Exa
date: 2026-10-19
url: https://www.youtube.com/watch?v=L4dUFimVDKU
batch: "Agent Maturity & Leadership"
format: talk plus hands-on audience exercise (~26.5 min; ~30 min exercise window largely uncaptioned/compressed)
tags: [backtesting, web-search, point-in-time-data, leakage, holdout, evaluation, exa-snapshot]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Backtest Your Agent Against Yesterday's Web — Ryan Ahern (Exa)

Self-identified as Ryan, "a full stack engineer here at Exa" ([0:13](https://youtu.be/L4dUFimVDKU?t=13)); surname per metadata. Vendor product talk (Exa Snapshot). Index size, latency and the OpenAI revenue figures are as spoken, unverified. Caption issues: "Hexo"/"X or"/"excess snapshot" = Exa/Exa Snapshot; "Quagen" = Qiagen. The announced ~30-minute exercise appears compressed in the video. **Coverage:** all 799 available caption segments read (0:01–26:34); caption-free 0:01–0:12 and 23:06–23:38 (on-stage prize handout), cause unknown, audio not checked. Exercise UI not seen.

## TL;DR
- AI is "searching a lot more" than humans ([1:41](https://youtu.be/L4dUFimVDKU?t=101)); Exa serves coding/agentic apps (Cursor docs lookups, Gamma), and finance users (hedge funds, VCs).
- Quality/cost/latency: a "regenerative benchmark" ([4:16](https://youtu.be/L4dUFimVDKU?t=256)) so it can't be trained on; returns only needed tokens to cut input cost; "sub-300" ms search ([5:21](https://youtu.be/L4dUFimVDKU?t=321)) up to a 20-minute run that found "3,212" video game publishers ([5:31](https://youtu.be/L4dUFimVDKU?t=331)).
- "Exa Snapshot" ([5:53](https://youtu.be/L4dUFimVDKU?t=353)): versions of pages in an index of "around 100 billion documents" ([6:30](https://youtu.be/L4dUFimVDKU?t=390)); "content versioning" by URL+date ([6:43](https://youtu.be/L4dUFimVDKU?t=403)) and "version search" executing a query as of a past date ([20:45](https://youtu.be/L4dUFimVDKU?t=1245)).
- Why: live search "leaks" future knowledge into evaluations of the past ([10:27](https://youtu.be/L4dUFimVDKU?t=627)) — a predictor reading "acquired" news gets a fake 100% … true positive rate ([10:44](https://youtu.be/L4dUFimVDKU?t=644)). Examples: OpenAI revenue "70 billion or 50 billion" accounting nuance ([7:49](https://youtu.be/L4dUFimVDKU?t=469)); adverse media (e.g. "Ed Sheeran", [14:00](https://youtu.be/L4dUFimVDKU?t=840)) for "KYB" or KYC ([9:05](https://youtu.be/L4dUFimVDKU?t=545)); "publish dates" of articles change for SEO ([12:39](https://youtu.be/L4dUFimVDKU?t=759)) so can't be trusted.
- Patterns: (1) gather historical features for an existing model; (2) add agentic web features one at a time and backtest each; (3) fully agentic predictor constrained to info available at the time; coding-model eval: "freeze" right before a PR was solved ([16:15](https://youtu.be/L4dUFimVDKU?t=975)). Prove value "not just like vibes" ([17:13](https://youtu.be/L4dUFimVDKU?t=1033)).
- Exercise: pick yes/no features to predict acquisitions, tested "1 day, 7" and 30 days before ([18:39](https://youtu.be/L4dUFimVDKU?t=1119)); "plus one point" per correct call, minus one per false alarm ([19:08](https://youtu.be/L4dUFimVDKU?t=1148)) over "10 companies" ([20:27](https://youtu.be/L4dUFimVDKU?t=1227)). Demo: leadership turnover catches Delivery Hero but false-alarms on Qiagen; adding "exploring a sale" ([21:19](https://youtu.be/L4dUFimVDKU?t=1279)) with AND improves score.
- Winners overfit: "publicly listed" ([23:45](https://youtu.be/L4dUFimVDKU?t=1425)); "other than Qiagen…" list ([23:51](https://youtu.be/L4dUFimVDKU?t=1431)); activist investor or "60% below" 5-year high or named "Dominion" ([24:39](https://youtu.be/L4dUFimVDKU?t=1479)–[24:42](https://youtu.be/L4dUFimVDKU?t=1482)). Lesson: he'd removed the "holdout" set ([24:08](https://youtu.be/L4dUFimVDKU?t=1448)) — always backtest with one. Snapshot is "an enterprise feature" ([25:58](https://youtu.be/L4dUFimVDKU?t=1558)).

## Architecture
```mermaid
flowchart LR
  F[Candidate yes or no features] --> AG[Agent predictor]
  SN[Snapshot search as of date T minus k] --> AG
  AG --> PRED[Prediction at 1 7 30 days before]
  PRED --> SC[Score vs known outcomes]
  HO[Holdout set] --> SC
  SC --> F
```

## Evidence
- Exercise results illustrate overfitting; no published accuracy numbers for Snapshot.

## Lessons
- Point-in-time data plus a holdout set is required to evaluate search-using agents honestly.

## Quotes
- "that also leaks kind of the future knowledge" ([10:27](https://youtu.be/L4dUFimVDKU?t=627)) — partial.

## Q&A
No formal Q&A; audience exercise and winners' features recorded above.

## Our analysis: layered context for Mahdi
- Reliable AI: temporal leakage is an under-discussed eval failure — great teaching example, with live overfitting as proof.
- Library angle: versioned web archives parallel archival practice (provenance, fixity).

## Key concepts
[[Backtesting agents]] · [[Temporal leakage]] · [[Point-in-time search]] · [[Holdout sets]] · [[Overfitting]] · [[Agentic web search]]

## Open questions
- How complete is version coverage for low-traffic pages at arbitrary past dates?

## References
- Talk: https://www.youtube.com/watch?v=L4dUFimVDKU
