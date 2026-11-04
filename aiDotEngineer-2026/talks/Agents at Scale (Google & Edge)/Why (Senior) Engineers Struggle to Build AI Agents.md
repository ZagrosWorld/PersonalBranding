---
title: "Why (Senior) Engineers Struggle to Build AI Agents"
speaker: Philipp Schmid
company: Google DeepMind
date: 2026-05-30
url: https://www.youtube.com/watch?v=3_gYbhABcAE
batch: "Agents at Scale (Google & Edge)"
format: lightning talk (~11 min)
tags: [mindset, evals, non-determinism, errors-as-inputs, bitter-lesson]
transcript: youtube-transcript-api (265 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Why (Senior) Engineers Struggle to Build AI Agents — Philipp Schmid

## TL;DR
Senior engineers struggle with agents because their habits come from **deterministic** software. Phil names the shifts needed:
1. Go from **traffic controller to dispatcher**: set the goal, not the route.
2. Text and meaning become the state, rather than fixed data structures.
3. Give the model trust, but verify.
4. **"Errors are just inputs."** Don't restart a 5–15-minute run when something fails.
5. **Move "from unit test to evals."** A prompt that "only works one out of 10 times" isn't production-ready.
6. **Build to delete.** "software is disposable".

## The problem
Traditional engineering assumes "when we provide input A for our code B, we will always get C" ([6:20](https://youtu.be/3_gYbhABcAE?t=380)). Agents break that assumption. The same input can take different paths, and quality is subjective. A research report is judged "good" or not; there is no single assertion that passes.

## The mental model
```mermaid
flowchart LR
  subgraph Old[Traditional software: traffic controller]
    Spec --> PRD --> Code --> Tests[Unit/Integration tests] --> Deploy
  end
  subgraph New[Agents: dispatcher]
    Goal[Define goal + tools] --> Run[Run agent] --> Observe[Observe traces] --> Eval[Evals on golden set<br/>LLM-judge / experts] --> Adjust[Adjust prompt/tools] --> Run
    Run -- error --> Back[Error fed back as input] --> Run
  end
```

## Points in detail
- **Dispatcher.** "traditional software is more like we acted as a traffic controller, right? We had control over the street lights or how fast you can go, which roads you can use … And now with agents, we are more of a dispatcher. We tell the agent, 'Hey, I want to go to London'" ([1:25](https://youtu.be/3_gYbhABcAE?t=85)).
- **Meaning is state.** For example, a subscription-cancellation flow where the agent works out intent as it goes rather than following a state machine. *(example from Gemini)*
- **Errors as inputs** ([5:04](https://youtu.be/3_gYbhABcAE?t=304)). "if something in your agent flow fails, we need to treat it as a normal input as very similar to a user input." For long runs, starting over wastes compute and loses context: "provide them back to the model, maybe have some other workarounds, some additional checks that we basically keep going forward in the flow" ([5:58](https://youtu.be/3_gYbhABcAE?t=358)). He compares this to Go returning `err` as a value.
- **Evals** ([6:16](https://youtu.be/3_gYbhABcAE?t=376)). "If you have a customer agent and the same prompt only works one out of 10 times, it's nothing really you want to put in production" ([6:53](https://youtu.be/3_gYbhABcAE?t=413)).
- **Build to delete** ([9:55](https://youtu.be/3_gYbhABcAE?t=595)). "the bitter lesson is what everyone of us is learning is like software is disposable. We are going to rebuild many, many times the same things with better models".

## Numbers
| Metric | Value | Source |
|---|---|---|
| Typical long agent run | 5–15 min | transcript |
| Flaky threshold example | 1 in 10 success | 6:53 |

## Lessons (checklist)
- [ ] Write goals and tools, not step-by-step flows.
- [ ] Keep the conversation and context as the state, and persist it.
- [ ] Catch tool errors and feed them back to the model. Never restart blindly.
- [ ] Measure pass rates on a golden set. Use an LLM judge or experts for subjective outputs.
- [ ] Expect to rewrite the harness when models improve.

## Q&A
None recorded. He invited "questions afterwards some concerns some bugs some issue".

## Verified quotes
> "The third one is errors are just inputs." — 5:04

> "we need to move from unit test to evals." — 6:16

## Related
[[Agents Building Agents]] · [[Building Conversational Agents]] · [[Event-Sourced Agent Harness Using Stream Processors]]
