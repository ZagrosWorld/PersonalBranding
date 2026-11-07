---
title: "How I automate my own job at Hugging Face using agents"
speaker: ["Niels Rogge"]
company: Hugging Face
date: 2026-08-20
url: https://www.youtube.com/watch?v=FLUoowDJg4I
batch: "Agent Maturity & Leadership"
format: talk (~20 min, slides and screenshots, no Q&A in captions)
tags: [outreach-automation, workflows-vs-agents, cron, claude-agents-sdk, open-models, modal, langfuse, disclosure]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# How I automate my own job at Hugging Face using agents — Niels Rogge (Hugging Face)

Self-identified as Niels, ML engineer at Hugging Face "for 5 years now" ([0:37](https://youtu.be/FLUoowDJg4I?t=37)); surname per metadata. Model names/benchmarks (GLM 5.2, Opus 4.8, DeepSeek V4, Composer 2.5) are as captioned and unverified; "Together Not AI" = Together AI; "Mac Mitchell" = Margaret (Meg) Mitchell; "process under it Modal" skill name is garbled. Comparative benchmark claims are his. **Coverage:** all 573 available caption segments read (0:01–20:18); caption-free 0:01–0:16 (intro music), cause unknown, audio not checked. Screenshots not seen.

## TL;DR
- Community science team = "Google Drive to the hub team" ([1:50](https://youtu.be/FLUoowDJg4I?t=110)): ask researchers to host weights/datasets on Hugging Face and link them to paper pages for discoverability; "hundreds of research papers" daily ([3:40](https://youtu.be/FLUoowDJg4I?t=220)) make manual GitHub issues/PRs unscalable.
- Stage 1 (built "in 2024", [6:04](https://youtu.be/FLUoowDJg4I?t=364)): a deterministic workflow following Anthropic's building-effective-agents advice — plain LLM API calls per step, no framework (pipeline diagram drawn with "Excalidraw MCP server in Cursor", [6:33](https://youtu.be/FLUoowDJg4I?t=393)). Runs as a Python cron "every night" ([7:07](https://youtu.be/FLUoowDJg4I?t=427)) on "GitHub Actions" ([7:23](https://youtu.be/FLUoowDJg4I?t=443)); tracing via "LangFuse" ([7:54](https://youtu.be/FLUoowDJg4I?t=474)). Finds GitHub URL → reads README → opens issue (not on HF) or PR (missing cards/metadata).
- Stage 2: follow-ups to replies, via a fully autonomous agent on the "Claude Agents SDK" ([9:26](https://youtu.be/FLUoowDJg4I?t=566)), citing a Cursor talk that replaced "12,000 lines of custom code" with a "200 lines of code skill" ([9:59](https://youtu.be/FLUoowDJg4I?t=599)–[10:04](https://youtu.be/FLUoowDJg4I?t=604)). Model now "GLM 5.2" via HF inference providers ([10:41](https://youtu.be/FLUoowDJg4I?t=641)); tool = Bash with HF CLI + HF CLI skill; deployed on "Modal" ([11:03](https://youtu.be/FLUoowDJg4I?t=663)) with containers "all in parallel" ([12:07](https://youtu.be/FLUoowDJg4I?t=727)), one agent loop per issue; invoked manually from a Cursor skill running "Composer 2.5" ([12:53](https://youtu.be/FLUoowDJg4I?t=773)) which fans out; results to "Slack" ([13:05](https://youtu.be/FLUoowDJg4I?t=785)).
- Disclosure: "I don't disclose that it's" an agent ([13:53](https://youtu.be/FLUoowDJg4I?t=833)), reasoning people would close bot issues. Only "two negative" comments so far ([14:31](https://youtu.be/FLUoowDJg4I?t=871)), e.g. "close this slop" ([14:36](https://youtu.be/FLUoowDJg4I?t=876)).
- Outcomes (anecdotes): a "400 GB" dataset offer ([15:21](https://youtu.be/FLUoowDJg4I?t=921)); "Paddle OCR" migrated models ([15:32](https://youtu.be/FLUoowDJg4I?t=932)); Tiny Recursive Models issue upvoted by "more than 60 people" ([16:56](https://youtu.be/FLUoowDJg4I?t=1016)); agent completed model-card templates and once credited him unprompted.
- Anti-slop: recommends "Hamel Husain"'s LLM Evals FAQ ([17:47](https://youtu.be/FLUoowDJg4I?t=1067)). Conclusions: open models now viable ("GLM 5.2", "Deep Seek V4", [18:10](https://youtu.be/FLUoowDJg4I?t=1090)–[18:12](https://youtu.be/FLUoowDJg4I?t=1092)); for him agents beat workflows; one CLI + one skill + sandbox; don't forget evals.
- Side projects: Daily Papers X account "crossed 90,000 followers" ([18:57](https://youtu.be/FLUoowDJg4I?t=1137)) using the same pipeline; a tweet with "2,000 likes" ([19:27](https://youtu.be/FLUoowDJg4I?t=1167)); reviving Papers With Code at "paperswithcode.co" ([19:51](https://youtu.be/FLUoowDJg4I?t=1191)).

## Architecture
```mermaid
flowchart LR
  AR[Nightly arXiv papers] --> WF[Deterministic workflow GitHub Actions cron]
  WF --> GI[GitHub issues or HF PRs]
  GI --> RP[Researcher replies]
  SK[Cursor skill] --> MD[Modal parallel containers Claude Agents SDK GLM]
  RP --> MD
  MD --> CLI[HF CLI via Bash]
  MD --> SL[Slack summary]
  WF --> LF[Langfuse traces]
```

## Evidence
- Thousands of issues, two negative replies (his count); follower/like counts. No formal eval numbers.

## Lessons
- Start deterministic; move to an agent loop when models make a CLI+skill sufficient.

## Quotes
- "I don't disclose that it's" an agent ([13:53](https://youtu.be/FLUoowDJg4I?t=833)) — partial quote, rest paraphrased.

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: clean workflow→agent evolution story in one person's job.
- Reliable AI: non-disclosure of automated outreach is a trust/ethics question worth discussing with an audience; we report his stated rationale without judging policy.

## Key concepts
[[Workflows vs agents]] · [[Cron agents]] · [[Skills plus CLI]] · [[Open-weight models]] · [[Agent disclosure]] · [[LLM observability]]

## Open questions
- What eval gates keep issue quality high at thousands per month?

## References
- Talk: https://www.youtube.com/watch?v=FLUoowDJg4I
