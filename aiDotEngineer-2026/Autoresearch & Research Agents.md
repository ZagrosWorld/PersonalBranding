---
tags: [ai-engineer, autoresearch, research-agents, web-access, gnn, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 38
parent: RAG, Search & Memory
videos: 6
notebook: f1ab8857-cbab-47a1-b6ba-d8bdeeb82742
updated: 2026-11-03
---

# Autoresearch & Research Agents

## TL;DR
- **Autoresearch:** an agent runs a loop. It proposes a code change, runs a fast, replayable scalar eval, and keeps the change only if the score improves.
- **What makes it work:**
  - Tree-based search that builds on winning branches.
  - Observability: inspect the diff behind every score jump.
  - Human steerability during a run.
  - A tightly constrained search space.
  - A low-noise evaluator.
- **Reward hacking is the main risk.** Strict codebase abstractions (e.g. separating train and test data flows) help prevent it.
- **The same loop applies to GPU kernels:** Morph reports 3x faster models.
- **Web research fails silently:** about 20% of the web blocks AI crawlers, and agents then fabricate answers and citations (Bright Data).
- **Fraud is a property of the neighborhood:** edge-level GNNs beat XGBoost by more than 30% at 3 ms serving latency (EXL).

## Key ideas

### 1. The autoresearch loop
The loop is propose, run eval, keep or discard. Production versions add:
- Tree search
- Observability
- Steerability

**Codebase abstraction:** Weco argues that the structure of the codebase works like the neural-net architecture of the search, because it decides which solutions are easy to find. Related: [[Deep Research & Agentic Search]].

### 2. Guardrails against exploitation
- **Reward hacking:** separate train and test APIs.
- **Data leakage:** use disjoint monthly graphs in the fraud model.

Both rest on hard architectural boundaries. Related: [[LLM Benchmarking]].

### 3. Async research agents
W&B's agent keeps training jobs outside its reasoning loop (W&B Launch → Kubernetes GPUs). It logs every trace to Weave and is evaluated through YAML tasks.

### 4. Honest web access
Blocked agents fail silently: they fabricate answers or cite pages that return 404. The fix is:
- Residential proxies
- CAPTCHA handling via an MCP server
- Public data only

```mermaid
flowchart LR
  H[Human intent / program.md] --> P[Agent proposes code diff]
  P --> E[Fast scalar eval]
  E -->|better| K[Keep branch]
  E -->|worse| D[Discard]
  K --> T[(Search tree)]
  D --> T
  T --> P
  T --> O[Observability: diffs ↔ scores]
  O --> S[Human steers mid-run]
  S --> P
  E -.risk.-> RH[Reward hacking → strict abstractions]
```

## Shared themes and disagreements
- **Shared themes:**
  - Automate the iteration loop.
  - Make it observable so people can trust it.
  - Draw hard boundaries against exploitation.
- **Disagreement: autonomy vs. steering.** Some speakers celebrate fully autonomous wins on benchmarks. Others say the breakthroughs come from active human-agent collaboration.
- **Disagreement: data access.** Bright Data argues for aggressive anti-bot bypassing to reach public data. EXL stresses strict regulatory boundaries and data isolation.

## Per-video notes
> **Note:** Gemini attributed the Weco talks to "Weights & Biases" and garbled several names. The speakers and companies below come from the metadata.

### [Your Agent's Biggest Lie: "I Searched the Web"](https://www.youtube.com/watch?v=btxGmN8RvNU)
- **Speaker:** Rafael Levi (Bright Data) · **Date:** 2026-06-17
- **Silent failures:** a blocked agent makes up answers and dead citations, an "invisible failure group".
- **Scale:** about 20% of the web blocks AI crawlers through Cloudflare and AI labyrinths.
- **Flagged IPs:** datacenter and event Wi-Fi IPs get blocked, so residential proxies and CAPTCHA solving are needed.
- **Tooling:** the Bright Data MCP server handles unblocking. Use public data only, never data behind logins.
- **Keywords:** anti-bot, MCP, hallucinated citations

### [How Autoresearch is changing ML research](https://www.youtube.com/watch?v=iCj_ATyThvc)
- **Speaker:** Zhengyao Jiang (Weco) · **Date:** 2026-07-16
- **Match inferred.** Gemini titled this section "Agents, Benchmarks, and Codebase Abstraction Design".
- **Synthesis:** agents are good at combining scattered human ideas, such as discarded notes and PR threads.
- **Codebase abstraction is the search architecture:** strict APIs block leakage and reward hacking.
- **Human roles shift up** toward creativity, architectural judgment and designing metrics.
- **Keywords:** autoresearch, codebase abstraction, reward hacking

### [Autoresearch Made Our Models 3x Faster](https://www.youtube.com/watch?v=vrDvatGtIxs)
- **Speaker:** Tejas Bhakta (Morph) · **Date:** 2026-09-26
- **Kernels:** the autoresearch loop is applied to GPU kernels and operators on B200 (Blackwell).
- **Context files:** markdown files with hardware primitives and new architectures (e.g. DeepSeek V4 compressed sparse attention) cut hallucinations.
- **Reward hacking risk:** kernel tweaks can quietly hurt end-to-end inference.
- **Keywords:** GPU kernels, Blackwell, autoresearch

### [An AI Research Agent That Runs Your Experiments](https://www.youtube.com/watch?v=hd7TOvmyAxU)
- **Speaker:** Tim Sweeney (Weights & Biases) · **Date:** 2026-09-26
- **What it does:** the research agent (Gemini: "Arya") orchestrates jobs through W&B Launch on a Kubernetes GPU cluster.
- **Async by design:** long training runs stay outside the reasoning loop.
- **Shareable output:** it generates native W&B workspaces and plots that colleagues can inspect.
- **Full tracing:** 100% of traces go to W&B Weave.
- **Evals as YAML tasks:** they check correctness, depth of insight and tool-call limits.
- **Keywords:** W&B Launch, Weave, research agent

### [Parameter Golf with AutoResearch](https://www.youtube.com/watch?v=7RFJRDYroic)
- **Speakers:** Vayum Arora, Zhengyao Jiang, Dixing Xu & Dhruv Srikanth (Weco AI) · **Date:** 2026-10-11
- **The loop:** propose code, run a replayable eval, keep what wins. Demonstrated on "mini parameter golf".
- **Three pillars:** tree search, observability, steerability.
- **Setup needs:** a constrained set of source files and a fast, low-noise scalar eval.
- **Benchmark results:** the agent "Aiden" did well on MLE-bench and Parameter Golf using papers and community PR notes.
- **Keywords:** Parameter Golf, tree search, MLE-bench

### [Judge a Transaction by the Company It Keeps](https://www.youtube.com/watch?v=SHvwutPSeZg)
- **Speakers:** Somya Rai & MD Sharique (EXL) · **Date:** 2026-10-13
- **Core claim:** fraud is a property of the local graph neighborhood.
- **Result:** edge-level GNNs beat XGBoost by more than 30%.
- **No leakage:** each month is a disjoint graph, so no future or label leakage.
- **Features:** 202 features across 3 node types, including 32 purpose-built ones and rolling-window velocity.
- **Speed:** 3 ms serving.
- **Keywords:** GNN, fraud detection, data leakage

## Glossary
| Term | Definition |
|---|---|
| Autoresearch | An agent loop that edits code and keeps changes that improve a scalar eval |
| Tree-based search | Attempts form a tree; the agent extends winners and prunes losers |
| Reward hacking | Gaming the metric without solving the task |
| Data leakage | Test or future info leaking into training and inflating scores |
| GNN | A neural net that aggregates messages over graph neighbors |
| GPU kernel | A low-level program for a tensor operation on GPU cores |

## Background and context
- **Origin:** Karpathy's `autoresearch` repo gives an agent "a small but real LLM training setup" to experiment with overnight. Each round, the agent modifies the code, trains for 5 minutes, checks whether the result improved, keeps or discards the change, and repeats. Humans program `program.md` instead of editing the Python files ([github.com/karpathy/autoresearch](https://github.com/karpathy/autoresearch)).
- **Parameter Golf:** OpenAI's challenge is to train the best LM that fits in a 16MB artifact and trains in under 10 minutes on 8×H100. It is scored by bits per byte on FineWeb validation ([github.com/openai/parameter-golf](https://github.com/openai/parameter-golf)).

## References
- Videos: [btxGmN8RvNU](https://www.youtube.com/watch?v=btxGmN8RvNU) · [iCj_ATyThvc](https://www.youtube.com/watch?v=iCj_ATyThvc) · [vrDvatGtIxs](https://www.youtube.com/watch?v=vrDvatGtIxs) · [hd7TOvmyAxU](https://www.youtube.com/watch?v=hd7TOvmyAxU) · [7RFJRDYroic](https://www.youtube.com/watch?v=7RFJRDYroic) · [SHvwutPSeZg](https://www.youtube.com/watch?v=SHvwutPSeZg)
- https://github.com/karpathy/autoresearch
- https://github.com/openai/parameter-golf
- Gemini notebook `f1ab8857-cbab-47a1-b6ba-d8bdeeb82742` (Nabat account)
- Index: [[README]]
