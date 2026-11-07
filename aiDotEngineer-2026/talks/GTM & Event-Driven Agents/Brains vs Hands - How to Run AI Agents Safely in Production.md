---
title: "Brains vs Hands: How to Run AI Agents Safely in Production"
speaker: [Viren Baraiya]
company: Orkes (Conductor)
date: 2026-10-08
url: https://www.youtube.com/watch?v=NaOkR3VSfR4
batch: "GTM & Event-Driven Agents"
format: talk + demo (~16 min)
tags: [harness, determinism, sagas, durable-execution, conductor, event-driven-agents, sre-agent, human-gate, idempotency]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# Brains vs Hands — Viren Baraiya (Orkes / Conductor)

Coverage (audit 2026-11-07): all 469 caption segments, 0:01–16:32, read end to end from the saved JSON.

## TL;DR
- Production agents go beyond chatbots. They include scheduled background workers, **event-driven agents** (alerts, OTel logs), long-running coordinators that watch other agents, and multi-agent systems.
- "your harness is the application", and agents are like single-responsibility microservices inside it.
- **Brains vs hands:** the LLM *plans*; the deterministic harness *executes*, with human gates, idempotency and recorded side effects.
- Agentic harnesses are "late bound sagas": a finite set of deterministic tools composed at runtime by the agent.
- Durability is "a cost of admission", not a feature.
- Demo: an SRE agent's plan (gather evidence → analyze logs → roll back → verify) is compiled by a "plan and compile" tool into a runnable Conductor workflow, over two loops.

## The problem
Some steps must never be non-deterministic: "Think about payments", or a production cluster restart ([5:11](https://youtu.be/NaOkR3VSfR4?t=311)). Harnesses run from seconds to months and wait on events, third parties and humans, across infrastructure that fails.

## Solution architecture
```mermaid
flowchart LR
  EV[Events / schedule<br/>alerts, logs, timers] --> H
  subgraph H[Harness = application, durable]
    S[State of the world<br/>completed work, side effects]
    S --> LLM[Brain: LLM plans multi-step]
    LLM --> PC[plan and compile tool]
    PC --> WF[Deterministic workflow<br/>Conductor]
    WF --> G{Human gate?<br/>e.g. Slack approval}
    G --> X[Hands: tools, APIs/MCP, systems<br/>idempotent or side effects recorded]
    X --> S
  end
```
- "the responsibility of a non-deterministic agent is to plan, is to plan what should happen next, not really to do things" ([8:16](https://youtu.be/NaOkR3VSfR4?t=496)).
- Restart example: the agent says a cluster is unhealthy; the harness decides how to restart it, so "every cluster restart is exactly same", with a human approval step for production ([8:46](https://youtu.be/NaOkR3VSfR4?t=526)).
- Demo, second iteration: it skipped the rollback "because it was already done in the first iteration" ([15:34](https://youtu.be/NaOkR3VSfR4?t=934)).

## Additional source detail (audit)
- **Audience check** ([0:30](https://youtu.be/NaOkR3VSfR4?t=30)–[1:02](https://youtu.be/NaOkR3VSfR4?t=62)): many hands went up for "running agents in production", compared with about one hand at a conference a couple of weeks earlier.
- **Concrete agent types** ([1:50](https://youtu.be/NaOkR3VSfR4?t=110)–[3:00](https://youtu.be/NaOkR3VSfR4?t=180)): an agent that runs every hour to check his schedule for anything new; agents reacting to alerts and to OTel logs; a coordinator that watches a long-running agent and can "nudge" it; multi-agent systems so that no single agent carries several responsibilities and risks hallucinating.
- **SRE harness inputs** ([4:05](https://youtu.be/NaOkR3VSfR4?t=245)–[4:20](https://youtu.be/NaOkR3VSfR4?t=260)): logging-system events, a Kubernetes cluster, metric systems and customer-service dashboards.
- **Why late binding helps** ([11:00](https://youtu.be/NaOkR3VSfR4?t=660)–[11:40](https://youtu.be/NaOkR3VSfR4?t=700)): you choose how far ahead the agent plans (one step or several). With n tools, the agent can build combinations of steps that a hand-written branching workflow could never enumerate ahead of time.
- **Demo flow** ([12:12](https://youtu.be/NaOkR3VSfR4?t=732)–[14:30](https://youtu.be/NaOkR3VSfR4?t=870)): the input goes to the LLM, which proposes a multi-step plan (it says the demo is "canned"). `plan and compile` turns it into a Conductor workflow. Iteration one analyzes logs, queries metrics, rolls back and verifies recovery. Iteration two checks downstream systems and completes. Loops can be triggered by events or on a schedule.
- **Close** ([14:45](https://youtu.be/NaOkR3VSfR4?t=885)–[16:15](https://youtu.be/NaOkR3VSfR4?t=975)): Conductor can run LangChain, OpenAI or other agents. There's a QR code, a Slack community and an Orkes booth demo.

## Numbers
Not stated. There are no metrics; the demo was pre-planned ("of course it's a demo so you know everything is kind of pre-planned").

## What failed / tried first
Hello-world agents (LLM plus a tool call) are "a very small narrow picture". Leaving approvals to the LLM risks it hallucinating that an approval isn't needed ([9:17](https://youtu.be/NaOkR3VSfR4?t=557)).

## Lessons
- Push determinism into the harness wherever it matters: payments, infrastructure, approvals.
- Plan several steps at a time, execute, observe state, then re-plan.
- Make execution idempotent, or record non-idempotent side effects for separate handling.
- Treat durability (recovery from failures and partitions) as a baseline requirement.
- Event and schedule triggers turn agents into background services.

## Quotes
- "Harness is the hands, the brain is the LLM." ([9:48](https://youtu.be/NaOkR3VSfR4?t=588))
- "When you think about agentic harnesses, they are essentially late bound sagas." ([10:18](https://youtu.be/NaOkR3VSfR4?t=618))
- "durability is a cost of admission" ([6:42](https://youtu.be/NaOkR3VSfR4?t=402))

## Tools and companies
Conductor (open-source workflow orchestration), Orkes (enterprise edition), Kubernetes, OTel ("hotel" in the auto-caption), Slack, MCP, LangChain, OpenAI agents.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** LLM plans, deterministic code acts is the core safety pattern; it matches Maersk's make-dumb-mistakes-impossible harness in the same batch ([[Tribal Dungeons of Global Shipping - AI Agents at Global Scale]]).
- **Software factory:** compile plans into workflows so every factory action is inspectable and replayable. See [[Durable Agents & Workflows]].
- **Personal brand:** "late bound sagas" connects agents to classic distributed-systems ideas, which is good for senior-engineer audiences.
- **Founder:** survival-app alerts as event-driven agents: the LLM triages, a deterministic workflow sends notifications.

## Key concepts
[[Brains vs hands]] · [[Late bound sagas]] · [[Durable execution]] · [[Event-driven agents]] · [[Plan and compile]] · [[Human gate]]

## Open questions
- How are bad plans rejected before compilation? (not covered)
- How is cost tracked for long-running harnesses? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=NaOkR3VSfR4
