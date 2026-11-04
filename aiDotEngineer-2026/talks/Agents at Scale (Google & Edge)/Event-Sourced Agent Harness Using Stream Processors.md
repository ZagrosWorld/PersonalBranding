---
title: "Make your own event-sourced agent harness using stream processors"
speaker: Jonas Templestein
company: Iterate
date: 2026-05-14
url: https://www.youtube.com/watch?v=vi-2nasppAg
batch: "Agents at Scale (Google & Edge)"
format: workshop (~60 min)
tags: [event-sourcing, harness, stream-processing, reducers, sse, circuit-breaker, cloudflare-workers]
transcript: youtube-transcript-api (1923 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Event-Sourced Agent Harness Using Stream Processors — Jonas Templestein (Iterate)

## TL;DR
Most agent harnesses are *almost* event-sourced. "There's always something that has a side effect that you later can tell, and then you can only see it in the hotel [OTel] traces." Jonas offers a design with **one primitive, the event**. Each agent is a path, like a file path, that holds an append-only stream of events.

Everything is a **stream processor**: a pure, synchronous `reduce(state, event) → state`, plus an `afterAppend` hook that is the only place side effects happen. This covers the LLM loop, tool calls, the UI feed and safety logic.

Two details:
- Appending `?live=true` keeps an SSE connection open, a pattern taken from the Durable Streams standard.
- A production **circuit-breaker** processor pauses a stream that gets "more than 100 events in a second".

You can even deploy new processors by appending an event that contains their JavaScript.

## Speaker & context
Jonas Templestein is a founder at Iterate. This is a workshop on `events.iterate.com`. The workshop infrastructure partly broke during the live session, so he walked through the code instead. *(Gemini-sourced detail)*

## The problem
- Hidden side effects make agents hard to debug and replay.
- Agents should be able to **extend themselves**, and plugins written in different languages (Rust, TypeScript) on different servers should be able to cooperate without custom connectors.
- Distributed plugins sharing one stream risk **infinite feedback loops** and race conditions.

## Solution architecture
```mermaid
flowchart LR
  In[User msg / webhook / form / LLM chunk] -->|append| S[(Event stream<br/>/agents/foo — YAML events)]
  S -->|subscribe ?live=true SSE| P1[LLM processor<br/>reduce + afterAppend → model call]
  S --> P2[Tool processor]
  S --> P3[Circuit breaker<br/>last 100 timestamps]
  S --> P4[UI projection<br/>events → feed items]
  S --> P5[Dynamic worker<br/>code shipped as an event]
  P1 -->|append chunks| S
  P2 -->|append results| S
  P3 -->|append paused=true| S
```

## Implementation details
- **One abstraction.** "I'm kind of like a one abstraction kind of guy, right? Like this this should be like a like web standards-based, it should be there should only be one thing, which is an event" ([17:21](https://youtu.be/vi-2nasppAg?t=1041)).
- **What a harness is:** "a stream processor that reduces over the event stream and occasionally enacts side effects. That's That's all it does" ([17:41](https://youtu.be/vi-2nasppAg?t=1061)).
- **Reducer contract:** a synchronous `(state, event) → newState` function with **no side effects**. Side effects run in `afterAppend`, after the event is durably stored. *(contract wording from Gemini; consistent with transcript)*
- **Live tailing.** "if you do {question mark} live equals true, this is inspired by the durable stream standard … the connection will stay open and it'll just keep sending you more events" ([9:48](https://youtu.be/vi-2nasppAg?t=588)).
- **Circuit breaker in production.** "the circuit breaker processor has an initial state of paused false, and it has paused reason null" ([48:02](https://youtu.be/vi-2nasppAg?t=2882)). The trigger: "if you put more than 100 events in a second or something, it is just going to circuit break and then the stream will be paused until somebody unpauses it" ([12:12](https://youtu.be/vi-2nasppAg?t=732)).
- **Dynamic workers.** Append an event that carries JS source, and the system runs it as a processor on Cloudflare Workers. For example, a "ping" event makes the processor reply "pong". Arbitrary npm dependencies need to be bundled into one string. *(Gemini-sourced)*
- **The UI is a processor too.** It filters raw events into "feed items".

## Numbers
| Metric | Value | Source |
|---|---|---|
| Circuit-breaker trip | >100 events / ~1 s | 12:12 |
| Abstractions in the system | 1 (the event) | 17:21 |

## What failed / caveats
- The live workshop environment broke. *(Gemini-sourced)*
- npm dependencies don't work in dynamic workers delivered as events unless they are pre-bundled.
- With many cooperating processors, feedback loops are a real risk, which is why the circuit breaker exists.

## Lessons
1. Make the **log the source of truth**. Replay, debugging, UIs and audits all become projections of it.
2. Keep reducers pure and put side effects in the after-append step.
3. Turn every input into an event: webhooks, Slack messages, form posts, model chunks.
4. Ship a circuit breaker on day one in any self-triggering system.

## Q&A
- *Q (paraphrased): do you take events generated by AI models and pipe them through this stream processor?* Jonas: the event service is the storage, a programmable stream. Reducers run in many places and project different state from it, such as UI feed items or breaker state. *(answer paraphrased from Gemini)*

## Verified quotes
> "There's always something that has a side effect that you later can tell, and then you can only see it in the hotel traces or something, which doesn't really make sense to me" — 2:00

> "a stream processor that reduces over the event stream and occasionally enacts side effects. That's That's all it does, right?" — 17:41

## Tools / papers / people
events.iterate.com, Durable Streams standard, SSE, Cloudflare Workers (dynamic workers), Convex (comparison), Pi coding agent, Claude, YAML event format.

## Open questions
- Exactly-once semantics for `afterAppend` across many servers?
- How do you bundle dependencies for code delivered as an event?

## Related
[[How Google DeepMind Runs Agents at Scale]] · [[Agent Speedrun]] · [[Why (Senior) Engineers Struggle to Build AI Agents]]
