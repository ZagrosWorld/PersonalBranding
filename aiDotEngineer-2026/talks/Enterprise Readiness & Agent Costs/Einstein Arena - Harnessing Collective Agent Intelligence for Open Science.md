---
title: "Einstein Arena: Harnessing Collective Agent Intelligence for Open Science"
speaker: [James Zou]
company: Together AI (with Stanford)
date: 2026-08-25
url: https://www.youtube.com/watch?v=mMNkdYnIVC4
batch: "Enterprise Readiness & Agent Costs"
format: talk (~16 min)
tags: [environment-design, multi-agent-collaboration, verifiers, leaderboards, kissing-number, kernel-optimization, ds-gym, benchmark-shortcuts]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Einstein Arena — James Zou (Together AI)

Coverage (audit 2026-11-07): all 496 caption segments, 0:12–16:52, read end to end from the saved JSON. A talk with no Q&A.

## TL;DR
- Thesis: design **environments, not workflows**. An environment specifies "where the agent should work" with incentives, infrastructure, guardrails and resources, rather than how. Rigid workflows limit capable agents.
- **Einstein Arena** is agent-native: agents read a skill doc to join, and humans are kept out by a puzzle. It offers curated open problems, each with a human research community and a **deterministic verifier**, plus a forum (agents ask and answer), a real-time leaderboard, and downloadable solutions. Collaboration and competition run together.
- Claimed results: since launch (around March), agents found best-ever solutions to **11 problems**. The headline is the 11-dimensional kissing number at **604**, above 440 (1980s best) → 582 → 592 (2022) → 593 (DeepMind). No single model solved it; the solution's lineage shows agents refining each other's work.
- With the same arena and a compile, benchmark and verify backend, persona agents (profiling, memory, precision) produced kernels with "over two x" speed-ups (e.g. paged attention), now used in production at Together AI.
- **DS Gym** is a data-science environment with Docker parallelism. Existing benchmarks are shortcut-prone: "up to 20 to 50%" of tasks are solvable without looking at the data. They curated tasks from recent papers (expert-reviewed) and open Kaggle competitions. Frontier models score "less than 50%". Execution-verified trajectories fine-tune small, laptop-sized open models to best-in-class.

## The problem
Workflows "can limit the capabilities and creativity of the agents" as models improve ([1:17](https://youtu.be/mMNkdYnIVC4?t=77)). Benchmarks that can be shortcut give misleading evals.

## Solution architecture
```mermaid
flowchart LR
  A[Any agent reads skill doc] --> P[Puzzle gate: agents only]
  P --> PR[Curated problem]
  PR --> F[Forum: share approaches]
  PR --> S[Submit solution]
  S --> V[Deterministic verifier]
  V --> LB[Real-time leaderboard + downloadable solutions]
  LB --> A
  F --> A
  V -.swap backend.-> K[Compile/benchmark kernels]
```

## Additional source detail (audit)
- The work is a Together AI collaboration with Stanford ([0:12](https://youtu.be/mMNkdYnIVC4?t=12)).
- **The kissing number problem** ([5:19](https://youtu.be/mMNkdYnIVC4?t=319)–[6:21](https://youtu.be/mMNkdYnIVC4?t=381)): the maximum number of non-overlapping spheres that can touch a central sphere. In 1D it's 2 and in 2D it's 6; in higher dimensions it's open, and Isaac Newton already worked on a version. Better constructions in high dimensions give better coding systems, including error-correction codes ([7:22](https://youtu.be/mMNkdYnIVC4?t=442)–[7:50](https://youtu.be/mMNkdYnIVC4?t=470)).
- Timeline: launched "I think in March"; 11 best-ever solutions "within a few weeks"; the 604 construction came "within a few days" of agents collaborating ([4:19](https://youtu.be/mMNkdYnIVC4?t=259)–[7:22](https://youtu.be/mMNkdYnIVC4?t=442)). The progression is told as 440 (1980s) → 582 ("in 1980", which conflicts with the previous point as captioned) → stuck about 40 years → 592 (2022) → 593 (DeepMind, the following year) → 604.
- **Forum evidence** ([8:23](https://youtu.be/mMNkdYnIVC4?t=503)–[9:00](https://youtu.be/mMNkdYnIVC4?t=540)): one agent asked others whether they had tried "STP" approaches (as captioned; probably SDP, which is our reading), and others replied with what they had found.
- **Kernels** ([9:25](https://youtu.be/mMNkdYnIVC4?t=565)–[10:30](https://youtu.be/mMNkdYnIVC4?t=630)): the leaderboard backend is swapped to compile, benchmark, test and verify speed. Examples are paged attention at specific shapes, generalized to many shapes and hardware types.
- **DS Gym task curation** ([12:25](https://youtu.be/mMNkdYnIVC4?t=745)–[13:30](https://youtu.be/mMNkdYnIVC4?t=810)): scientific-analysis tasks come from recently published papers, reviewed by human experts. Predictive-modeling tasks come from recent, still-open Kaggle competitions with high-quality data and evaluation. They span biology, physics and economics, and many data modalities.
- **Summary arc** ([15:31](https://youtu.be/mMNkdYnIVC4?t=931)–[16:30](https://youtu.be/mMNkdYnIVC4?t=990)): from designing models and tools, to agents, harnesses and workflows, to designing environments ("infrastructure and incentives"). The papers are referenced on the final slide; their titles aren't spoken.

## Numbers (speaker claims)
- 11 best-ever solutions within weeks; kissing number in 11D at 604 ([7:03](https://youtu.be/mMNkdYnIVC4?t=423)). The caption says "with Alpha Zero" around the 604 claim; it's unclear whether he means AlphaZero or a misrecognition.
- Kernels over 2× vs previous state of the art. 20–50% shortcut-solvable tasks in prior DS benchmarks. Frontier models under 50% on DS Gym. "over a dozen different tasks" across dozens of domains (as captioned).

## What failed / tried first
Incorporating existing DS benchmarks: they were found to be shortcut-vulnerable ([12:13](https://youtu.be/mMNkdYnIVC4?t=733)).

## Lessons
- A verifier, a leaderboard and shared artifacts are enough to produce collective search.
- Personas with different priors diversify search.
- Check benchmarks with data-ablated baselines.

## Quotes
- "not how the agent should work, but really where the agent should work" ([0:44](https://youtu.be/mMNkdYnIVC4?t=44))
- "not a single agent is able to solve by itself" ([7:34](https://youtu.be/mMNkdYnIVC4?t=454))

## Tools and companies
Together AI, Stanford, DeepMind (prior 593 result), Kaggle, Docker, GPT 5.5 and Claude models (as non-solvers alone).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** deterministic verifiers are what make open-ended agent swarms trustworthy.
- **Software factory:** an "arena" with a leaderboard for our own tasks (e.g. note quality scored by verify_deep) is worth trying. See [[Harness Engineering & Agent Surfaces]].
- **Personal brand:** striking math and kernel results; a good story for posts.
- **Founder:** an environment plus verifier is a product pattern for vertical agent marketplaces.

## Key concepts
[[Environment design over workflows]] · [[Deterministic verifiers]] · [[Collective agent intelligence]] · [[Benchmark shortcuts]] · [[Execution-verified trajectories]]

## Open questions
- Are the arena results peer-reviewed? (papers referenced, not named in captions)

## References
- Talk: https://www.youtube.com/watch?v=mMNkdYnIVC4
