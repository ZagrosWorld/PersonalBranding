---
title: "Posts: Multi-agent verification"
note: "[[notes/multi-agent-systems]]"
research: "[[research/multi-agent-systems]]"
pillars: [evals-and-reliability, demo-vs-production]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Multi-agent verification

Credit line: *Idea from IBM Technology's "Multi AI Agent Systems: When One AI Brain Isn't Enough": https://www.youtube.com/watch?v=kYkZI3oj2W4*

## LinkedIn

**Hook options**
1. Your AI agent is never unsure. That's the problem.
2. NASA solved multi-agent verification in 1969.
3. Confidence without verification is a liability, not a feature.

**Post (≈209 words)**

> Your AI agent is never unsure. That's the problem.
>
> IBM Technology makes a simple point: a single agent gives a wrong answer with the same confidence as a right one. There's no built-in 'let me double check'.
>
> Humans solved this a long time ago:
> → Medicine has second opinions and tumor boards
> → Banks use the four-eyes principle
> → Pilots have co-pilots and checklists
> → Apollo 11 had Mission Control, where one 'no-go' paused the mission
>
> The AI version is three roles:
> 1. A generator drafts the answer
> 2. A verifier checks facts
> 3. An adversary tries to break it
> If they agree, you've earned some confidence. If they don't, escalate to a human.
>
> But it isn't free, and it doesn't always help:
> • Anthropic's multi-agent research system beat a single agent by 90.2% on its internal eval, but used about 15x the tokens of a chat.
> • Google Research found multi-agent setups improved parallel tasks by up to 80.9% but made sequential planning 39-70% worse.
>
> So use the video's test: what happens when your AI is wrong? If it's a bad movie pick, one agent is fine. If it's a lawsuit or patient harm, verification belongs in the design.
>
> [FILL: a high-stakes workflow where you added a verifier]
>
> Video: https://www.youtube.com/watch?v=kYkZI3oj2W4

**Hashtags:** #MultiAgentSystems #AIAgents #AIReliability #AIGovernance

## X single post

**Hook options**
1. Your AI agent is never unsure. That's the bug.
2. NASA did multi-agent verification in 1969.

**Post (244 chars)**
> Single AI agents give wrong answers with full confidence.
> Fix for high-stakes work: generator + verifier + adversary. Disagreement = escalate to a human.
> Low stakes? One agent is fine.
> IBM Technology: https://www.youtube.com/watch?v=kYkZI3oj2W4

## X thread (7 posts)

**Hook options**
1. Why one AI agent isn't enough for high-stakes work. 🧵
2. Mission Control for AI agents. 🧵

1/ Why one AI agent isn't enough for high-stakes decisions. 🧵

2/ A single agent is wrong with the same confidence as when it's right. No uncertainty meter.

3/ Humans already designed around this: second opinions, tumor boards, four-eyes sign-off, co-pilots.

4/ Apollo 11 Mission Control: specialists per system, a go/no-go poll, one no-go pauses everything.

5/ AI version: generator drafts, verifier checks, adversary attacks. Disagreement → human.

6/ Costs are real: Anthropic saw ~15x chat tokens. Google found multi-agent hurt sequential planning by 39-70%.

7/ Test: what happens when your AI is wrong? Answer that first.
https://www.youtube.com/watch?v=kYkZI3oj2W4

**Hashtags (X):** #AIAgents #MultiAgent

## Visual suggestion
Mission Control console row labelled Generator / Verifier / Adversary, each with a GO or NO-GO light.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
