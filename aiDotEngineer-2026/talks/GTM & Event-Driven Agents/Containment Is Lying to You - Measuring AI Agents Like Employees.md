---
title: "Containment Is Lying to You: Measuring AI Agents Like Employees"
speaker: [Michael (head of developer community), Dan (co-founder & CPO)]
company: Druid AI
date: 2026-10-12
url: https://www.youtube.com/watch?v=PwCSYy-oGsM
batch: "GTM & Event-Driven Agents"
format: talk (~22 min)
tags: [agent-metrics, containment, scorecard, governance, agent-mandate, drift, conversational-ai, banking, roi]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# Containment Is Lying to You — Druid AI

Coverage (audit 2026-11-07): all 434 caption segments, 0:01–21:59, read end to end from the saved JSON.

## TL;DR
- Containment ("the percent of conversation handle without a human") is easy to measure and appears on every dashboard, but it misleads. In the intern analogy, intern A contains 80% and intern B contains 96%, yet A is the better hire. A's escalations include *designed* handoffs: a mortgage payoff question is a refinance signal, so it goes to a senior banker.
- Druid's reference model has pillars in two groups: **configured** (what exists before the agent runs) and **runtime** (tasks and outputs), with **governance** across both. It has 26 components.
- Each component scores 0 (missing), 1 (measurable) or 2 (managed, meaning tracked over time). The weights favour business over technical: governance 39%, mandate 26%, platform 12, outputs 9.
- Result: agent A scores 83% overall and wins every cluster except skills.
- Re-measure every week against a human baseline. A "vanity" dashboard can stay flat at 92% while the real score slides from 83 to 60.

## The problem
Customers kept asking "How do we actually tell if our AI agent is effective? Which numbers matters?" ([0:31](https://youtu.be/PwCSYy-oGsM?t=31)). Teams focus on technical aspects first and look at business effects later.

## Solution architecture
```mermaid
flowchart TD
  G[Governance 39%<br/>error tolerance, risk, compliance,<br/>observability, drift, accuracy/hallucination, tone]
  subgraph Configured
    M[Mandate 26%<br/>scope, business impact/ROI, policies,<br/>isolated context, security, budget]
    P[Platform 12%<br/>memory, central handoff/action center, orchestration]
    S[Skills & tools<br/>granularity, discoverability, central repo]
  end
  subgraph Runtime
    T[Tasks: logged input, context, success criteria]
    O[Outputs 9%: validated against criteria]
  end
  G --- M & P & S & T & O
  M & P & S & T & O --> SC[Score: each of 26 components 0/1/2, weighted]
  SC --> W[Weekly re-run vs human baseline]
```
- Error tolerance depends on the setup. Autonomous agents need a higher target; in human-AI collaboration "60% error tolerance might be good" ([9:38](https://youtu.be/PwCSYy-oGsM?t=578)).
- Mandate example: "I expect this agent to achieve 70% contract renewal" as the ROI target ([11:38](https://youtu.be/PwCSYy-oGsM?t=698)).
- Security: "I don't give give him access to an MCP server with 4,000 tools" ([12:10](https://youtu.be/PwCSYy-oGsM?t=730)). Budget: avoid the surprise that the agent "consumed 20K" in a week.
- Runtime: success criteria must be linked to each task, or the outcome "will be impossible to judge" ([15:23](https://youtu.be/PwCSYy-oGsM?t=923)).

## Additional source detail (audit)
- **Speakers** ([0:01](https://youtu.be/PwCSYy-oGsM?t=1)): Michael, head of developer community at Druid AI, and Dan, co-founder and chief product officer. Surnames aren't given in the transcript. Druid is a conversational-AI company with "hundreds of customers across EMIA and Americas" (EMEA).
- **Scoring nuance** ([5:30](https://youtu.be/PwCSYy-oGsM?t=330)–[6:20](https://youtu.be/PwCSYy-oGsM?t=380)): a score of 1 doesn't need automation. A component that can be observed and measured by hand counts, for example reading the defined risk. A score of 2 means tracked and analyzed over time, "because everything it's in a dynamic".
- **Envisioning use** ([8:20](https://youtu.be/PwCSYy-oGsM?t=500)–[9:00](https://youtu.be/PwCSYy-oGsM?t=540)): departments compete over who gets AI first under a board mandate, and the framework helps decide.
- **Sample governance readings** ([9:30](https://youtu.be/PwCSYy-oGsM?t=570)–[11:20](https://youtu.be/PwCSYy-oGsM?t=680)): risk scored "97%" because risk compliance was defined; compliance with "sock 2 and back policies" (captioned; SOC 2 and probably bank policies); observability logs input, reasoning, decisions and integration calls; drift stays within the go-live baseline; "accuracy 3% hallucination", partly automatic and partly from manual annotation; tone and sentiment extracted from conversations.
- **Skills cluster** ([14:21](https://youtu.be/PwCSYy-oGsM?t=861)–[15:00](https://youtu.be/PwCSYy-oGsM?t=900)): it checks granularity, discoverability and orchestration, how thin or large the combined prompt is, and whether skills come from a central repository, are built on the spot, or are hand-coded. Agent B had more skills but lacked explainability, success tracking and governance compliance.
- **ROI reframe** ([18:30](https://youtu.be/PwCSYy-oGsM?t=1110)–[19:40](https://youtu.be/PwCSYy-oGsM?t=1180)): the CFO fear is "whose job is it" taking. The reframe: what did the agent take off your plate, and what did that free you to do?
- **Reveal** ([19:40](https://youtu.be/PwCSYy-oGsM?t=1180)–[20:15](https://youtu.be/PwCSYy-oGsM?t=1215)): "the intern was never hypothetical". The 80/20 split comes from Druid's 2026 AI adoption benchmark for financial services, built on anonymized, aggregated production data. The report is free to download via QR code. Druid's booth was LG11.

## Numbers (speaker / vendor claims)
| Claim | Value | Source |
|---|---|---|
| Intern A vs B containment | 80% vs 96% (B escalates "four") | [1:01](https://youtu.be/PwCSYy-oGsM?t=61) |
| Framework size | "26 components" | [4:44](https://youtu.be/PwCSYy-oGsM?t=284) |
| Weights | governance "39%", mandate "26%", platform "12", outputs "9" | [6:52](https://youtu.be/PwCSYy-oGsM?t=412) |
| Agent A final score | "83%" | [16:25](https://youtu.be/PwCSYy-oGsM?t=985) |
| Drift example | dashboard "flat 92%" vs score "sliding from 83 to 60" | [17:59](https://youtu.be/PwCSYy-oGsM?t=1079) |
| Containment by industry (Druid 2026 benchmark) | financial services 80, healthcare 87, HR/IT 93, higher education 99 | [20:05](https://youtu.be/PwCSYy-oGsM?t=1205) |
| Benchmark data window | "15 months of the production AI agent data" | [20:37](https://youtu.be/PwCSYy-oGsM?t=1237) |
The talk names "six pillars" ([3:42](https://youtu.be/PwCSYy-oGsM?t=222)) and later "seven pillars" ([17:28](https://youtu.be/PwCSYy-oGsM?t=1048)); that is inconsistent in the source.

## What failed / tried first
Treating containment as the success metric. Bolting governance on after a technical build.

## Lessons
- Weigh business outcomes above technical sophistication.
- A handoff can be a feature: higher-ed containment of 99 isn't "better than banking"; banking simply designs in more handoffs.
- Define a mandate per agent: scope, ROI target, allowed systems, allowed users, budget.
- The best agent is not the one with the most tools; it uses tools effectively.
- Unlike a job interview, the evaluation never ends.

## Quotes
- "you stop debating whether the agent feels ready and you move the discussion based on the facts" ([5:16](https://youtu.be/PwCSYy-oGsM?t=316))
- "when you hire a person, the interview ends, right? But when you hire an agent, it never ends." ([17:59](https://youtu.be/PwCSYy-oGsM?t=1079))
- "The agent made the banker better at banking" ([19:33](https://youtu.be/PwCSYy-oGsM?t=1173))

## Tools and companies
Druid AI (reference model, scorecard, 2026 AI adoption benchmark report), SOC 2, MCP (as a risk example).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the 0/1/2 maturity score (missing, measurable, managed) is a simple, reusable rubric for agent readiness.
- **Software factory:** apply the same idea to factory metrics: PRs-merged is the containment of coding agents. Pair it with [[Evaluating Shipped Agents]].
- **Personal brand:** containment is lying is a contrarian, shareable claim; the industry numbers are vendor data, so cite them as such.
- **Founder (health app):** design escalation as a feature, routing risk signals to humans, and don't optimise for lower escalation.

## Key concepts
[[Containment rate]] · [[Agent mandate]] · [[Agent scorecard]] · [[Designed handoff]] · [[Agent drift]] · [[Human baseline]]

## Open questions
- How exactly is the 83% computed per component? (only the weights are shown)
- Is the benchmark method public? (report download only)

## References
- Talk: https://www.youtube.com/watch?v=PwCSYy-oGsM
