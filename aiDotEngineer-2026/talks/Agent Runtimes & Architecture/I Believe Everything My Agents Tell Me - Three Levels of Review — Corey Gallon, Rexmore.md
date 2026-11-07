---
title: "I Believe Everything My Agents Tell Me: Three Levels of Review"
speaker: ["Corey Gallon"]
company: Rexmore
date: 2026-10-13
url: https://www.youtube.com/watch?v=dYh7TQkuYFE
batch: "Agent Runtimes & Architecture"
format: recorded talk (~12 min, three case studies, no Q&A)
tags: [agent-review, verification, independent-replication, adversarial-review, cold-reviewers, artifacts, accounting, legal]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# I Believe Everything My Agents Tell Me: Three Levels of Review — Corey Gallon (Rexmore)

Speaker does not state his name or company in captions; both per metadata. URL captioned "gallon.me" ([11:40](https://youtu.be/dYh7TQkuYFE?t=700)) — spelling unverified. All figures (tokens, error rates, durations) are self-reported from his own sessions. **Coverage:** all 341 available caption segments (0:00–12:11) read; no caption-free stretches ≥10 s. Slides not seen. Appears to be a scripted/recorded talk; no Q&A.

## TL;DR
- Over "107 billion tokens" this year ([0:07](https://youtu.be/dYh7TQkuYFE?t=7)); in "about four in 10 sessions" an agent got something important wrong ([0:17](https://youtu.be/dYh7TQkuYFE?t=17)) — before review, not in final outputs.
- Three failure modes: "overstate what they" did ([0:44](https://youtu.be/dYh7TQkuYFE?t=44)); get "the facts wrong" ([0:51](https://youtu.be/dYh7TQkuYFE?t=51)); get "the reasoning wrong" ([2:46](https://youtu.be/dYh7TQkuYFE?t=166)). Each review level is "an agent skill" ([1:12](https://youtu.be/dYh7TQkuYFE?t=72)).
- Level 1 (overstatement): the job specifies the deliverable file, location and a check command, plus known shortcuts; reviewer ends with "Artifact verified with a fingerprint" ([1:47](https://youtu.be/dYh7TQkuYFE?t=107)) or "artifact missing with the reason" ([1:53](https://youtu.be/dYh7TQkuYFE?t=113)); the dispatcher reruns the check. Done alone "isn't a permissible answer" (paraphrase, [2:03](https://youtu.be/dYh7TQkuYFE?t=123)).
- Level 2 (facts): find a control in the source; two identically-instructed agents work independently — "Neither one sees the other's work" ([2:21](https://youtu.be/dYh7TQkuYFE?t=141)); a third compares line by line against the source and "never forces a match" ([2:41](https://youtu.be/dYh7TQkuYFE?t=161)).
- Level 3 (reasoning): self-audit labelling each claim as "measured, checked" against source, inferred or assumed ([3:00](https://youtu.be/dYh7TQkuYFE?t=180)); cold persona reviewers with no history "read it cold" ([3:20](https://youtu.be/dYh7TQkuYFE?t=200)); after revision, "Brand new reviewers" check the final ([10:59](https://youtu.be/dYh7TQkuYFE?t=659)). Reviews take "minutes, not hours" ([3:50](https://youtu.be/dYh7TQkuYFE?t=230)).
- Case 1 — memory leak in an open-source dictation app, grew to "9 GB" ([4:09](https://youtu.be/dYh7TQkuYFE?t=249)); three times an agent said something untrue ([4:24](https://youtu.be/dYh7TQkuYFE?t=264)): a sub-agent used the wrong tool and the expected file "didn't exist" ([4:47](https://youtu.be/dYh7TQkuYFE?t=287)); with level 1 tasking, a failed instrumented build was reported honestly — "25 compiler" errors, partial ([5:19](https://youtu.be/dYh7TQkuYFE?t=319)), "19 minutes" and "16 million tokens" ([5:29](https://youtu.be/dYh7TQkuYFE?t=329)–[5:32](https://youtu.be/dYh7TQkuYFE?t=332)). An agent blamed the library — "This is solid enough to file." ([6:07](https://youtu.be/dYh7TQkuYFE?t=367)) — but had skipped a required step; another overstated the fix. PR went up with "honest numbers" ([6:43](https://youtu.be/dYh7TQkuYFE?t=403)) and was merged; reviews ~"15 minutes", ~"6 million tokens" ([6:50](https://youtu.be/dYh7TQkuYFE?t=410)–[6:52](https://youtu.be/dYh7TQkuYFE?t=412)).
- Case 2 — portfolio-company accounting from scanned statements: an agent suggested "spot-checking" ([7:19](https://youtu.be/dYh7TQkuYFE?t=439)) — unacceptable. Statement balances as "the control total" ([7:52](https://youtu.be/dYh7TQkuYFE?t=472)); two independent extractions, a third reconciler, two more checkers — "fan-out, fan-in" ([8:20](https://youtu.be/dYh7TQkuYFE?t=500)); "56" differences found ([8:37](https://youtu.be/dYh7TQkuYFE?t=517)); the year balanced "to the penny" ([8:45](https://youtu.be/dYh7TQkuYFE?t=525)); ~"20 minutes", "7.5 million tokens" ([8:47](https://youtu.be/dYh7TQkuYFE?t=527)–[8:50](https://youtu.be/dYh7TQkuYFE?t=530)).
- Case 3 — vendor billing "demand letter" ([9:06](https://youtu.be/dYh7TQkuYFE?t=546)): self-audit passed; cold reviewers (our "litigator", vendor's counsel, an auditor, [9:47](https://youtu.be/dYh7TQkuYFE?t=587)) found "A three-year auto-renewal clause" ([10:11](https://youtu.be/dYh7TQkuYFE?t=611)) renewed under "three weeks earlier" ([10:16](https://youtu.be/dYh7TQkuYFE?t=616)); the drafter had "deleted a line" with the renewal ([10:31](https://youtu.be/dYh7TQkuYFE?t=631)); verdict: do not send; "15 minutes", "13 million tokens" ([10:51](https://youtu.be/dYh7TQkuYFE?t=651)). Rewritten and re-reviewed.
- Skills open-sourced; write-up at "gallon.me" ([11:40](https://youtu.be/dYh7TQkuYFE?t=700)). Trust comes from review — "not by me" ([12:11](https://youtu.be/dYh7TQkuYFE?t=731)).

## Architecture
```mermaid
flowchart TB
  J[Job spec with artifact and check command] --> W[Worker agent]
  W --> L1[Level 1 artifact verified or missing]
  L1 --> L2A[Independent agent A]
  L1 --> L2B[Independent agent B]
  L2A --> REC[Reconciler against source control total]
  L2B --> REC
  REC --> SA[Level 3 self audit claim labels]
  SA --> CR[Cold persona reviewers]
  CR --> FR[Fresh final reviewers]
  FR --> OUT[Relied-upon output]
```

## Evidence
- Three detailed case studies with self-reported durations and token costs; the 4-in-10 rate is from his own session analysis.

## Lessons
- Demand artifacts, not claims; use independent replication with source controls; use context-free adversarial reviewers for high-stakes text.

## Quotes
- "Neither one sees the other's work." ([2:21](https://youtu.be/dYh7TQkuYFE?t=141))
- "It never forces a match." ([2:41](https://youtu.be/dYh7TQkuYFE?t=161))

## Q&A
None (no Q&A in captions).

## Our analysis: layered context for Mahdi
- Reliable AI: probably the most actionable reliability method in the dataset so far — tiered review scaled to stakes, with costs.
- Librarian lens: control totals and independent double-keying mirror classic data-entry and cataloguing QA.

## Key concepts
[[Three levels of review]] · [[Artifact verification]] · [[Independent replication]] · [[Control totals]] · [[Cold reviewers]] · [[Claim labelling]] · [[Fan-out fan-in]]

## Open questions
- How often do cold reviewers produce false positives that waste revisions?

## References
- Talk: https://www.youtube.com/watch?v=dYh7TQkuYFE
