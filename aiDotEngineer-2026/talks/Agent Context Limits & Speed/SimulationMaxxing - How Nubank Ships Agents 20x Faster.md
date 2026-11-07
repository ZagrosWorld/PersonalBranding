---
title: "SimulationMaxxing: How we ship agents 20× faster"
speaker: [Aman Gupta, Shreya Rajpal]
company: Nubank + Snowglobe
date: 2026-07-29
url: https://www.youtube.com/watch?v=KMR_RBoCa4M
batch: "Agent Context Limits & Speed"
format: talk (~16 min)
tags: [simulation, evals, synthetic-personas, customer-support-agents, ab-testing, sim-to-real, gepa, self-improving-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# SimulationMaxxing — Aman Gupta (Nubank) + Shreya Rajpal (Snowglobe)

## TL;DR
- The thesis: "If you generate your eval data in sim instead of waiting on production data you can ship agents 20x faster" ([1:04](https://youtu.be/KMR_RBoCa4M?t=64)).
- Evals are metrics plus data. Metrics have a playbook (LLM judges aligned to humans, auto-prompt tuning); **data is the bottleneck**, because each agent data point is a stateful multi-turn trajectory.
- Snowglobe wraps the agent without code changes, mocks its tools, and drives it with personas whose grounding data (fake address, card) stays consistent. The outputs are thousands of conversations, scored per turn by judges.
- Nubank's loop: ship → observe → build robust evals (GEPA prompt optimization) → run sim plus real data through the evals → optimize the harness → ship.
- Reported results: one agent's TNPS doubled, one case of SSR +4%, regressions caught before production, and open-source model swaps screened in sim.

## The problem
Both usual sources of eval data hurt. Manual authoring means hand-planning trajectories and consistent state. Production traces are "almost free" but mean "you're testing on real live users", and parallel experiments are hard ([5:28](https://youtu.be/KMR_RBoCa4M?t=328)). Production A/B tests depend on sparse, noisy feedback forms and "can take forever" ([6:17](https://youtu.be/KMR_RBoCa4M?t=377)).

## Solution architecture
```mermaid
flowchart LR
  A[Real agent<br/>wrapped by Snowglobe SDK, no code change] --- M[Mocked tools<br/>consistent state]
  P[Personas, use cases,<br/>grounding data: address, card, account] --> SIM[Simulation runs]
  A --> SIM
  M --> SIM
  SIM --> D[Thousands of multi-turn conversations]
  D --> JDG[Judges, per-turn scores]
  PROD[Production traces] --> EV[Robust evals<br/>LLM judges aligned to humans, GEPA]
  JDG --> EV
  EV --> OPT[Optimize harness, prompts, tools, model]
  OPT -->|only best candidate| AB[One production A/B test] --> SHIP[Ship] --> PROD
```
- Persona example: "Maria Souza", 34, a designer and first-time credit-card customer, who writes curt one-line messages ([8:46](https://youtu.be/KMR_RBoCa4M?t=526)).
- Sim-to-real check: eval correlation between sim and real data was "pretty high", and human review was done ([11:22](https://youtu.be/KMR_RBoCa4M?t=682)).

## Numbers (speaker claims)
- Nubank: 135 million customers (Brazil, Mexico, Colombia); quarterly revenue over 5 billion in Q1 2026 ([0:32](https://youtu.be/KMR_RBoCa4M?t=32)).
- "80% of our domain expert labels confirmed that sims give us usable data", for mature and greenfield agents alike ([11:22](https://youtu.be/KMR_RBoCa4M?t=682)).
- One agent's TNPS "has 2xed" ([11:55](https://youtu.be/KMR_RBoCa4M?t=715)); SSR improved by 4% in one case ([12:57](https://youtu.be/KMR_RBoCa4M?t=777)).
- Release cycle: from "a few weeks" to "less than a day", sometimes hours ([6:12](https://youtu.be/KMR_RBoCa4M?t=372)).
- Instead of around 10 A/B tests a quarter, run candidates through sim and launch one, skipping "the first five or six".
- The 20x figure is stated as the headline; no derivation was shown. Average TNPS of five agents is shown as a chart only, with no values in the transcript; some agents are said to approach or exceed human quality.

## What failed / tried first
Hand-curated offline evals (days) and production A/B monitoring (weeks, noisy). "You don't know if your agent is good, you don't know if your evals are good" was "me a few quarters ago" ([9:49](https://youtu.be/KMR_RBoCa4M?t=589)).

## Lessons
- Move the eval-data bottleneck into simulation, but measure the sim-to-real gap (offline, online, human review) before trusting it.
- Grounding data must stay consistent across tool calls, or the simulation is useless.
- Screen many variants (prompts, harnesses, open-source models) in sim; spend scarce production A/B slots on the winner.
- Watch the TNPS vs self-service-rate trade-off; they report improving both.

## Quotes
- "evals are really only about two things, right? There's metrics and there's data." ([3:07](https://youtu.be/KMR_RBoCa4M?t=187))
- "for multi-turn agents each data point is a trajectory with a lot of internal tool calls that all need state" ([4:10](https://youtu.be/KMR_RBoCa4M?t=250))
- "you really need to close out the sim toreal gap" ([15:04](https://youtu.be/KMR_RBoCa4M?t=904)), as captioned (meaning sim-to-real).

## Tools and companies
Nubank ("New Bank" in captions), Snowglobe ("Snow Globe"), GEPA ("Japa" in captions), LLM-as-judge, open-source models. A KDD paper was mentioned ("KD paper", to be presented in Korea in August).

## Q&A
None recorded.

## Our analysis: layered context for Mahdi
- **Reliable AI:** simulation is only as good as its measured agreement with reality; the 80% expert-usable figure is the key trust number.
- **Software factory:** a persona-driven simulator as the CI gate for agents. Pairs with [[Self-Improving Agents]] and [[LLM-as-Judge & Eval Basics]].
- **Personal brand:** the metrics have a playbook, data does not framing is quotable.
- **Founder:** for a survival or health app, simulated personas (panicked, low-literacy, offline) are a cheap way to test before any real users.

## Key concepts
[[Agent simulation]] · [[Synthetic personas]] · [[Sim-to-real gap]] · [[TNPS]] · [[Self-service rate]] · [[GEPA]]

## Open questions
- How was the "20x" computed? (not shown)
- What exactly were the sim-vs-real correlation values? (described as high only)

## References
- Talk: https://www.youtube.com/watch?v=KMR_RBoCa4M
- Nubank KDD paper (QR code in the talk; title not in the transcript)
