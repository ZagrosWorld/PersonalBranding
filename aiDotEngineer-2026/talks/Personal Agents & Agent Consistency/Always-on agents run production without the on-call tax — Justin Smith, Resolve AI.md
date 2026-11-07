---
title: "Always-on agents run production without the on-call tax"
speaker: ["Justin Smith"]
company: Resolve AI
date: 2026-08-09
url: https://www.youtube.com/watch?v=vSx5IULvBns
batch: "Personal Agents & Agent Consistency"
format: talk (~25 min) with Slack demo; audience show-of-hands, no Q&A in captions
tags: [background-agents, sre, on-call, deployment-monitoring, production-context, slack, resolve-ai]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# Always-on agents run production without the on-call tax — Justin Smith (Resolve AI)

Self-identified as Justin Smith, founding product engineer at Resolve AI, formerly "Splunk" ([0:37](https://youtu.be/vSx5IULvBns?t=37)) and "VMware" ([0:43](https://youtu.be/vSx5IULvBns?t=43)). Vendor talk; product capabilities as claimed. The "70%" statistic ([1:50](https://youtu.be/vSx5IULvBns?t=110)) is attributed to an unnamed survey. "granola" ([2:27](https://youtu.be/vSx5IULvBns?t=147)) is an interruption from his meeting app. **Coverage:** all 769 available caption segments (0:01–24:53) read; caption-free 0:01–0:12 (intro music) and 24:39–24:53 (closing), cause unknown, audio not checked. Demo screens not seen. No Q&A; brief audience call-outs captioned.

## TL;DR
- AI coding increases PR size and speed; per a survey he cites, "70%" of engineer time is not writing code but running it ([1:50](https://youtu.be/vSx5IULvBns?t=110)) — platform, scaling, incidents, on-call, runbooks, escalations. Coding was never "the big bottleneck" ([2:22](https://youtu.be/vSx5IULvBns?t=142)). The end of the "token max" ([2:51](https://youtu.be/vSx5IULvBns?t=171)) means "full stack AI" ([3:00](https://youtu.be/vSx5IULvBns?t=180)): context and domain, not just models.
- Resolve agents: an "on-call agent" ([4:54](https://youtu.be/vSx5IULvBns?t=294)) for alert triage and root cause (on-call is a "nightmare", [5:11](https://youtu.be/vSx5IULvBns?t=311)); incident coordination; "background agents" ([5:56](https://youtu.be/vSx5IULvBns?t=356)) for the long tail. Underlying learning system keeps an evolving model of the environment and causal chains.
- Audience examples of non-coding agents: "Meeting review" ([8:25](https://youtu.be/vSx5IULvBns?t=505)), market research, "Therapy" ([8:38](https://youtu.be/vSx5IULvBns?t=518)).
- Long-tail work: watching deploys, morning digests, "P99" drift ([9:35](https://youtu.be/vSx5IULvBns?t=575)), "capacity report" ([9:50](https://youtu.be/vSx5IULvBns?t=590)), recurring health checks. Task = execution + production context; context is what says a metric "smells" off ([10:43](https://youtu.be/vSx5IULvBns?t=643)).
- Background agent principles: when (schedules, e.g. on-call handover "every Thursday" [11:37](https://youtu.be/vSx5IULvBns?t=697); event streams like CI/CD, Slack; messages), how (always on in the cloud, in a "sandbox" with a file system [12:25](https://youtu.be/vSx5IULvBns?t=745), with learning loop/memory), what (task system, your skills, integrations).
- Four workloads: "deployment monitoring" ([13:47](https://youtu.be/vSx5IULvBns?t=827)) — CI/CD checks aren't exhaustive and "feature flag"/infra changes often go unmonitored ([14:40](https://youtu.be/vSx5IULvBns?t=880)); scheduled health/anomaly checks (including time-limited watches); operational reports/handoffs; "first responder" to engineering questions in Slack ([15:49](https://youtu.be/vSx5IULvBns?t=949)), which may DM the owner: "Can you confirm" this ([17:01](https://youtu.be/vSx5IULvBns?t=1021)).
- Demo (fake environment): a "GitHub tag" ([17:45](https://youtu.be/vSx5IULvBns?t=1065)) triggers release watching with a custom plan — checkout "replaces currency service" ([18:58](https://youtu.be/vSx5IULvBns?t=1138)), check latency, errors and the "Kafka" pipeline ([19:03](https://youtu.be/vSx5IULvBns?t=1143)); not hard-coded, may recheck in "3 days" ([19:36](https://youtu.be/vSx5IULvBns?t=1176)). Handoff report adjusted by replying "Make it shorter" ([20:37](https://youtu.be/vSx5IULvBns?t=1237)); a channel watcher that "passively" decides whether to answer ([21:12](https://youtu.be/vSx5IULvBns?t=1272)). Setup by conversation; Slack or "MS Teams" ([22:02](https://youtu.be/vSx5IULvBns?t=1322)) as surface; accessible via "MCP servers" ([23:36](https://youtu.be/vSx5IULvBns?t=1416)).
- Takeaway: operational cost lies in "environment complexity" ([24:05](https://youtu.be/vSx5IULvBns?t=1445)); background agents are schedule/trigger-driven and composable.

## Architecture
```mermaid
flowchart LR
  TR[Schedules, events, Slack messages] --> BA[Background agent in cloud sandbox]
  BA --> CTX[Production context and learning memory]
  CTX --> BA
  BA --> INT[Integrations: telemetry, GitHub, Kafka metrics]
  BA --> OUT[Slack or Teams reports, answers, DMs]
  OUT -->|feedback make it shorter| BA
```

## Evidence
- Demo in a fake environment; no outcome metrics. Survey statistic unsourced in captions.

## Lessons
- Give monitors change-aware plans per release; let agents ask a human privately before answering publicly.

## Quotes
- "metric smells" off — partial ([10:43](https://youtu.be/vSx5IULvBns?t=643))

## Q&A
None in captions (only audience call-outs during a show-of-hands).

## Our analysis: layered context for Mahdi
- Software factories: more generated code shifts load to operations; background agents are the factory's maintenance crew.
- Reliable AI: confidence-gated answering with a human confirm step is a usable trust pattern.

## Key concepts
[[Background agents]] · [[Production context]] · [[Deployment monitoring]] · [[On-call agents]] · [[Agent triggers]] · [[Confidence-gated answers]]

## Open questions
- How is enough confidence to answer measured and audited?

## References
- Talk: https://www.youtube.com/watch?v=vSx5IULvBns
