---
tags: [ai-engineer, agents, edge-ai, google, event-sourcing, evals, skills, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 02
parent: Agents in Production
videos: 10
notebook: f68724a2-a944-47f3-8d34-c60c8d476313
method: METHOD.md v1 (transcript-first; quotes & numbers verified against transcripts)
updated: 2026-11-04
---
Up: [[README]] · Parent theme: Agents in Production

# Agents at Scale (Google & Edge)

> **10 talks · ~6 hours of video · all 10 transcripts fetched and checked.** Each talk has a full note in `talks/Agents at Scale (Google & Edge)/`. This page is the synthesis: what the talks agree on, where they differ, and a playbook to apply.
> **Provenance:** every number and quote marked with a timestamp was checked as a substring of the transcript. Claims marked *(Gemini)* come from the NotebookLM-style deep answer and were **not** found in the transcript.

## TL;DR (Chain-of-Density, 3 passes)
1. **Mindset.** Engineers stop being *traffic controllers* and become *dispatchers*. They set goals and tools, treat **errors as inputs**, and swap unit tests for **evals** ([[Why (Senior) Engineers Struggle to Build AI Agents|Schmid]]).
2. **Self-improvement.** Evals on an SME-built golden set let a *coding agent* hill-climb another agent: **67% → 86%** in about 10 iterations, with no cheating ([[Agents Building Agents|Graziano]]).
3. **State.** State belongs on the server or in a log:
   - Gemini's Interactions API keeps history server-side, which gives **2–3× better cache rates** and **90% cheaper** cached input ([[Building Conversational Agents|Schaeff & Schmid]]).
   - Iterate goes further and makes **everything an event**, with pure reducers and side effects after append ([[Event-Sourced Agent Harness Using Stream Processors|Templestein]]).
4. **Control.** Hard limits sit **outside the prompt**: hooks that cap tool calls at 3 ([[Agent Speedrun|AWS]]), circuit breakers at more than 100 events per second (Iterate), quotas plus 24/7 SRE watch ([[How Google DeepMind Runs Agents at Scale|DeepMind]]).
5. **Context.** Context is curated, not dumped:
   - **Progressive skill loading** helps both 2B on-device models and DeepMind's internal skill library ([[TLMs - Tiny LLMs and Agents on Edge Devices with LiteRT-LM|Brick]]).
   - A **two-speed document layer**: fast Rust LiteParse first, VLM only on hard pages ([[Document Context Layer for AI Agents|Liu]]).
6. **Products.** Vertical products win by turning the medium into constrained code or components with a verification gate:
   - Video becomes Remotion React code ([[Agentic Video Editor for Mass Consumer|Reelful]]).
   - Web pages become pre-built AEM blocks filled by Gemma 4 on Cerebras at about 2,300 tok/s ([[Agentic Sites|Adobe]]).

---

## Talk index
| # | Talk | Speaker · Company | Date | Length | Core idea | Note |
|---|---|---|---|---|---|---|
| 1 | Building Conversational Agents | Thor Schaeff, Philipp Schmid · Google DeepMind | 2026-04-30 | workshop ~100 min | Server-side state (Interactions API) + native-audio Live API | [[Building Conversational Agents]] |
| 2 | TLMs: Tiny LLMs & Agents on Edge | Cormac Brick · Google | 2026-05-03 | ~80 min | 100–500M fine-tuned + 2–5B system models; skills on device; LoRA hot-swap | [[TLMs - Tiny LLMs and Agents on Edge Devices with LiteRT-LM]] |
| 3 | Event-sourced agent harness | Jonas Templestein · Iterate | 2026-05-14 | ~60 min | One primitive (event), reducers, after-append effects, circuit breaker | [[Event-Sourced Agent Harness Using Stream Processors]] |
| 4 | How DeepMind Runs Agents at Scale | KP Sawhney, Ian Ballantyne · DeepMind | 2026-05-24 | ~25 min | Quotas, model mixing, mock TPUs, skill sprawl | [[How Google DeepMind Runs Agents at Scale]] |
| 5 | Why (Senior) Engineers Struggle | Philipp Schmid · DeepMind | 2026-05-30 | ~11 min | Dispatcher mindset, errors-as-inputs, evals, build-to-delete | [[Why (Senior) Engineers Struggle to Build AI Agents]] |
| 6 | Agents Building Agents | Alfonso Graziano · Nearform | 2026-06-28 | ~28 min | Coding agent hill-climbs target agent on golden set | [[Agents Building Agents]] |
| 7 | Agentic Video Editor | Ekaterina Deyneka · Reelful | 2026-08-18 | ~10 min | Plan → sandbox → Remotion code → verify → render | [[Agentic Video Editor for Mass Consumer]] |
| 8 | Agentic Sites | Carlos Sanchez · Adobe | 2026-08-29 | ~20 min | Intent-personalized pages from blocks, ~1 s via Cerebras | [[Agentic Sites]] |
| 9 | Document Context Layer | Jerry Liu · LlamaIndex | 2026-09-23 | ~22 min | Parse fast → escalate; extraction w/ citations; ParseBench | [[Document Context Layer for AI Agents]] |
| 10 | Agent Speedrun | E. Fuentes Leone, S. Subramani · AWS | 2026-10-11 | ~50 min | Strands + hooks (≤3 tools) + steering + AgentCore | [[Agent Speedrun]] |

**Reading order for a newcomer:**
1. #5 (mindset, 11 min)
2. #6 (evals loop)
3. #10 (a concrete harness)
4. #3 (state model)
5. #1 (Gemini APIs)
6. #4 (org scale)
7. #9 (data layer)
8. #2 (edge)
9. #7 and #8 (products)

---

## The batch in one picture
```mermaid
flowchart TB
  subgraph Mindset["Mindset (#5)"]
    D[Dispatcher: goals + tools] --> EI[Errors are inputs]
    EI --> EV[Evals not unit tests]
  end
  subgraph Improve["Improvement loop (#6)"]
    GS[(Golden set w/ SMEs)] --> SC[Scorers]
    SC --> CA[Coding agent edits prompts/tools]
    CA --> TA[Target agent] --> SC
  end
  subgraph Runtime["Runtime & state (#1 #3 #10)"]
    LOG[(Event log / server-side interactions)]
    H[Hooks · circuit breakers · quotas]
    LOG <--> AG[Agent loop]
    H --> AG
  end
  subgraph Context["Context supply (#2 #4 #9)"]
    SK[Skills, progressively loaded]
    DOC[Doc layer: LiteParse → VLM, BM25/grep/vector]
    MM[Model mix: Gemma local / Gemini frontier]
  end
  subgraph Product["Vertical products (#7 #8)"]
    CODE[Medium as code/blocks] --> VER[Verification gate] --> OUT[Render / page]
  end
  Mindset --> Improve --> Runtime
  Context --> Runtime --> Product
```

---

## Theme 1: The dispatcher mindset
Philipp Schmid's eleven-minute talk (#5) sets up the whole batch. "traditional software is more like we acted as a traffic controller … And now with agents, we are more of a dispatcher" (#5). He lists six shifts, and the other nine talks each implement one or more of them:

| Shift (Schmid) | Where the batch implements it |
|---|---|
| Dispatcher, not controller | Reelful's creative plan + agent in sandbox (#7); Adobe's intent → blocks (#8) |
| Text/meaning is the state | Interactions API server history (#1); Iterate event log (#3) |
| Trust but verify | Reelful verification layer (#7); AWS steering + tone guardrail (#10) |
| **Errors are just inputs** | Iterate: errors are events reduced like any other (#3); AWS: blocked tool call returned to the model (#10) |
| **Unit tests → evals** | Nearform golden set + scorers (#6); Adobe Promptfoo per site (#8); LlamaIndex ParseBench (#9); DeepMind mock-TPU evals (#4) |
| Build to delete | Brick: fine-tune tiny models per task, swap LoRAs (#2); DeepMind: new models every few weeks (#1, #4) |

Why it is hard for seniors: their instincts (determinism, restart on failure, assert equality) are exactly what fails here. "If you have a customer agent and the same prompt only works one out of 10 times, it's nothing really you want to put in production" (#5).

## Theme 2: Evals as the engine of progress
Three kinds of eval show up:
1. **Agent-behaviour evals on a golden set** (#6). Built "together with the subject matter experts". Advanced cases check which tools were called and with what arguments. Nearform's naive agent scored **18%**, which is just what the LLM weights know. Automated iteration brought it to **83%**. A real client agent went **67% → 86%** "without actually cheating".
2. **Prompt × model × provider matrices** (#8). Adobe found quality "is very dependent on the site", so they run a prompt suite across many models and providers in **Promptfoo** for each site.
3. **Component benchmarks** (#9). **ParseBench**, with "2,000 human-verified pages", grades parsers on tables, charts, content faithfulness and semantic formatting. It is "optimized for just how AI agents are actually able to understand these documents".

DeepMind (#4) adds a cost angle: evaluate harnesses against **mock TPUs** "so that … you can test the harness itself and and the agentic flow, but not necessarily using up a ton of uh, TPU hours".

**The anti-cheating rule (#6).** When an agent optimizes another agent, the golden set and the scorers are read-only. If they aren't, a coding agent will happily "improve" the score by editing the test.

## Theme 3: Where state lives
| Approach | Talk | State location | Benefit | Cost / caveat |
|---|---|---|---|---|
| Client-managed history | (baseline) | client array resent every turn | simple, portable | breaks cache if edited; bloated payloads |
| Server-side interactions | #1 Gemini Interactions API | server, keyed by `previous_interaction_id` | 2–3× cache hit, 90% cheaper cached input, branching | 1 day (free) / 55 days (paid) retention; 1M-token ceiling |
| Event-sourced log | #3 Iterate | append-only per-path stream, YAML events | full replay & debuggability; plugins in any language; `?live=true` SSE | needs pure reducers, loop protection, bundling for dynamic code |
| Managed sessions + memory | #10 AWS AgentCore | runtime sessions 15 min–8 h; short + long-term memory | zero-config, observability built in | vendor lock; memory strategy choice |
| Durable trace + human review | #4 Antigravity | agent manager traces | supervision at scale | quota-bound |

These are one idea at different strengths. **Stop sending the world on every turn; keep an authoritative history the agent can append to and branch from.** Iterate is the strongest version, since even LLM token chunks are events. Gemini's API is the most convenient. AgentCore is the most managed.

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Gemini Interactions (server state)
  C->>S: create(input, tools)
  S-->>C: id=A, function_call(read_file)
  C->>C: run tool
  C->>S: create(function_result, previous_interaction_id=A)
  S-->>C: id=B, text (cache hit on A's prefix)
  C->>S: create(new input, previous_interaction_id=A)  %% branch
  S-->>C: id=C (alternate path)
```

## Theme 4: Hard controls outside the model
Every production talk puts a non-LLM brake on the loop:
- **Tool-call budget hook** (#10). `BeforeInvocation` resets a counter and `BeforeToolCall` blocks the call when the count is over 3: "a hard stop rate limiter … stop it at three". The model sees "block lookup because it's exceeded the number of times". Caveat *(Gemini)*: blocking a call does not end the turn.
- **Circuit breaker processor** (#3). State is `paused: false, pause_reason: null`. More than 100 events in about a second pauses the stream "until somebody unpauses it".
- **Quotas + humans** (#4). Per-user and per-team quotas, plus SREs who watch "24/7" and ask you to "stop this job".
- **Constrained decoding** (#2). The LiteRT-LM runtime applies constrained decoding only while the model emits a function call.
- **Plan approval gate** (#7). No sandbox time is spent until the user approves the creative plan.
- **Steering & tone guardrails** (#10). Business order (lookup before refund) and tone rules: "don't overpromise … don't blame the customer acknowledge the customer's frustration".

```mermaid
flowchart LR
  Req[User request] --> Gate{Plan approved?}
  Gate -- no --> Req
  Gate -- yes --> Loop[Agent loop]
  Loop --> Hook{Tool budget ≤ 3?}
  Hook -- no --> Block[Return 'blocked' as input]
  Block --> Loop
  Hook -- yes --> Tool[Run tool] --> Log[(Append event)]
  Log --> CB{>100 events/s?}
  CB -- yes --> Pause[Pause stream]
  CB -- no --> Loop
  Loop --> Steer{Steering: order + tone ok?}
  Steer -- revise --> Loop
  Steer -- ok --> Out[Respond]
```

## Theme 5: Context is curated
- **Progressive skill disclosure.** DeepMind (#4) and Brick (#2) independently reach the same rule: show the model a short skill index and load full skill text and tools on demand. For small on-device models this is essential. A "more condensed context window" will "up your batting average" (#2). At Google scale, the other problem is **skill sprawl**, so the library needs curation (#4).
- **Two-speed documents** (#9). Agents first do "a fast pass over all the documents" with LiteParse ("Rust-based … the fastest open-source parser out there"). They call a VLM parser as a tool only for hard pages. Retrieval is a **toolbox** ("BM25, grep, vector search, reading, and scrolling"), not a single embedding index.
- **RAG over a site as grounding** (#8). Adobe uses "the whole site as a corpus" to fill blocks, never to write free HTML.
- **Vendor skills for coding agents** (#1). Google publishes agent skills and MCP docs so your IDE agent writes current Gemini code instead of outdated SDK calls.

## Theme 6: Right-sizing models and compute
| Tier | Size | Example | Use | Talk |
|---|---|---|---|---|
| Tiny in-app | 100–500M | FunctionGemma 270M | single task, fine-tuned (40-something% → 86% on 10 functions) | #2 |
| System on-device | 2–5B | Gemma 4 small variants | OS-shared assistant, skills | #2 |
| Local open weights | — | Gemma 4 on own GPU/TPU | bulk agent work, "effectively free from a quota perspective" | #4 |
| Fast-inference hosted | — | Gemma 4 on Cerebras | real-time page assembly, ~2,300 tok/s, ~1 s | #8 |
| Frontier | — | Gemini 3 Flash / 3.1 Flash Live | hard reasoning, voice | #1, #4 |

Rule from the batch: **route by difficulty and latency budget, not by habit.** Fine-tune small models narrowly. Hot-swap **8–100 MB LoRAs** instead of loading new models. Reserve frontier quota for the hard steps.

## Theme 7: Real-time and multimodal
The Live API (#1) is the batch's real-time reference:
- Native audio end-to-end with no STT/TTS cascade.
- **97 languages** in preview.
- Video at "a maximum frame rate of one frame per second": a camera, a canvas or a screen share.
- Two transports: a server proxy (FastAPI ↔ WS), or client-direct with **ephemeral tokens** so keys never reach the browser.
- "Thinking" comes back as text events and is not spoken *(Gemini)*.

Open gaps: speaker locking and diarization (pranksters saying "delete the file"), and native WebRTC.

Edge (#2) is the other way to cut latency. "Being able to do that offline and on the edge is key to be able to meet latency or user experience requirements."

## Theme 8: Vertical agents = medium-as-code + verify
Reelful (#7) and Adobe (#8) share a blueprint:
1. **Turn the medium into something agents already handle well.** Reelful uses Remotion, "videos as code, as React code", because "agents are really good at writing code". Adobe uses **pre-built AEM blocks**.
2. **Constrain the agent's freedom.** Reelful uses cut rules, font pairs and templates. Adobe enforces brand guidelines with blocks only.
3. **Verify before shipping.** Reelful's verification layer checks the composition renders and retries. Adobe runs per-site Promptfoo evals.
4. **Keep a human escape hatch.** Reelful has a built-in editor for trims and caption fixes. Adobe's marketers set the strategy.
5. **UX for non-prompters.** Reelful's directional templates work "Even without any prompt". Adobe puts a single search box on the site.

---

## Cross-talk comparison
| Dimension | #1 Gemini | #2 Edge | #3 Iterate | #4 DeepMind | #5 Mindset | #6 Nearform | #7 Reelful | #8 Adobe | #9 LlamaIndex | #10 AWS |
|---|---|---|---|---|---|---|---|---|---|---|
| Primary concern | API ergonomics, voice | latency/privacy | debuggability | quota/compute | engineer habits | reliability | consumer UX | brand + speed | doc context | production control |
| State model | server interactions | on-device | event log | agent manager | text as state | — | sandbox + composition | stateless per request | doc store + index | AgentCore sessions/memory |
| Control mechanism | — | constrained decoding | circuit breaker | quotas + SRE | verify | read-only evals | plan gate + verify | blocks only | citations + confidence | hooks + steering |
| Eval approach | — | task accuracy | — | mock TPUs | evals over tests | golden set hill-climb | verification layer | Promptfoo per site | ParseBench | — |
| Headline number | 90% cheaper cache; 2–3× | 40→86% | >100 ev/s | 24/7 | 1-in-10 | 67→86% | — | 2,300 tok/s | 2,000 pages | ≤3 tools |

## Verified numbers (all from transcripts)
| Number | Meaning | Talk (timestamps in talk note) |
|---|---|---|
| 90% | cached input tokens cheaper | #1 |
| 2–3× | cache-rate gain with server-side state | #1 |
| 1 day / 55 days | interaction retention free / paid | #1 |
| 1M tokens | Gemini context ceiling (error beyond) | #1 |
| 97 | Live API languages (preview) | #1 |
| 1 fps | max Live video rate | #1 |
| 2–5B | system on-device model range | #2 |
| 100–500M | reliable fine-tuned tiny models | #2 |
| 270M | FunctionGemma params | #2 |
| ~40% → 86% | fine-tune gain, 10 functions | #2 |
| 8–100 MB | LoRA adapter size | #2 |
| >100 events/s | Iterate circuit-breaker trip | #3 |
| 24/7 | DeepMind SRE monitoring | #4 |
| 1 in 10 | "flaky" prompt success | #5 |
| 5–15 min | long agent run (restart is costly) | #5 |
| 18% → 83% | naive agent after ~10 iterations | #6 |
| 67% → 86% | real agent after ~10 iterations | #6 |
| 2,200–2,300 tok/s | Gemma 4 on Cerebras | #8 |
| ~1 s | LLM time per personalized page | #8 |
| < 1 hour | new URL → agentic site | #8 |
| 10T+ pages | knowledge locked in docs | #9 |
| 2,000 pages | ParseBench, human-verified | #9 |
| 99–~100% | accuracy needed in regulated extraction | #9 |
| 3 | max tool calls per request (hook) | #10 |
| 15 min – 8 h | AgentCore session length | #10 |

*Not verified (Gemini only):* ~1,200 tokens/frame, 15 min / 2 min Live session caps, ~80 DeepMind skills, 1.64 s round trip and "15 prompts / 50+ models" at Adobe, a16z Speedrun funding for Reelful, and the context-window / memory-pointer content attributed to the AWS talk.

---

## Playbook: shipping an agent at scale (synthesized)
1. **Write the goal, not the flow** (#5). Define tools and success criteria.
2. **Build the golden set with SMEs on day one** (#6). Include tool-call expectations. Make it read-only for any automated optimizer.
3. **Choose a state model** (#1, #3, #10). Use server-side interactions for simplicity, an event log for replay and multi-language plugins, or managed sessions for speed to production. **Never edit past turns** if you want cache hits.
4. **Add brakes outside the prompt** (#3, #4, #10). Tool budget hooks, a circuit breaker, per-user quotas, and a plan-approval gate for expensive work.
5. **Treat errors as inputs** (#5, #10). Return blocked or failed tool results to the model and don't restart long runs.
6. **Curate context** (#2, #4, #9). Use a skill index with on-demand loading, a central skill registry, and a fast parse pass with VLM escalation plus a multi-tool retrieval kit.
7. **Right-size models** (#2, #4, #8). Use fine-tuned tiny or local models for bulk work, fast-inference hardware where latency is the product, and frontier models for hard steps.
8. **Constrain outputs to components** (#7, #8). Use code (Remotion, React) or design-system blocks, then **verify before render**.
9. **Hill-climb with a coding agent** (#6). Fix one failure class per iteration and log hypotheses. A human reviews every sprint.
10. **Observe and supervise** (#4, #10). Use agentic observability (traces, not RAM), with humans on the "digital assembly line".
11. **Build to delete** (#5). Expect to rewrite the harness when the next model lands.

### Anti-patterns called out
- Stuffing every tool or skill into the prompt of a small model (#2, #4).
- Restarting a 15-minute agent run on the first error (#5).
- Letting an optimizer edit its own tests (#6).
- Generating whole pages or sites freely under brand constraints (#8).
- Running a VLM on every page inside the agent loop (#9).
- Hidden side effects that only show up in OTel traces (#3).
- Shipping keys to the browser instead of using ephemeral tokens (#1).

---

## Glossary
- **Interactions API**: Gemini's stateful API, launched in beta in December. It handles models and agents through one surface and chains turns with `previous_interaction_id`.
- **Live API**: Gemini's websocket API for native audio and video (Gemini 3.1 Flash Live).
- **Ephemeral token**: a short-lived credential minted server-side so clients can connect directly.
- **Implicit caching**: the server reuses encoded prefixes. Cached input is about 90% cheaper.
- **Event sourcing**: the state is a fold (reduce) over an append-only event log.
- **Stream processor**: `reduce(state, event)` plus an `afterAppend` side-effect hook (Iterate).
- **Durable Streams / `?live=true`**: a standard for long-lived SSE tails of a stream.
- **Circuit breaker**: a processor that pauses a stream on runaway event rates.
- **Golden dataset**: SME-curated inputs with expected outputs and tool calls, used for evals.
- **Auto-research**: Karpathy's idea of agents iterating experiments, applied here to agent optimization.
- **Progressive disclosure (skills)**: show a one-line skill index and load full instructions on demand.
- **Skill sprawl**: duplicated or stale skills piling up in a big organization.
- **TLM**: a "tiny LLM", about 100–500M parameters, fine-tuned for one task.
- **LiteRT / LiteRT-LM**: Google's on-device runtime (formerly TF Lite) and its LLM layer.
- **AOT for NPU**: ahead-of-time compiled NPU-specific artifact. CPU and GPU share one file.
- **LoRA hot-swap**: switching small adapters on a loaded base model.
- **Constrained decoding**: restricting tokens to valid syntax while the model emits a function call.
- **Remotion**: React framework for videos as code.
- **AEM Edge Delivery Services**: Adobe's edge content platform built on blocks.
- **Promptfoo**: an eval tool for prompt × model × provider matrices.
- **LiteParse / LlamaParse**: LlamaIndex's fast Rust OSS parser / commercial VLM-hybrid parser.
- **ParseBench**: a 2,000-page human-verified benchmark for document parsing aimed at agents.
- **Strands Agents**: AWS's open-source, model-agnostic agent harness (MCP, A2A).
- **Hooks / steering**: Strands lifecycle callbacks and guidance handlers for workflow and tone.
- **AgentCore**: AWS's managed agent runtime, memory, gateway and observability.

## Open questions across the batch
- How should agent workloads be priced when "token-hungry" use breaks subscription models? (#4)
- Server-side compaction beyond 1M tokens (#1), compared with replaying from an event log (#3).
- Exactly-once side effects in event-sourced harnesses that span many servers (#3).
- Combining several skills on 2B models without the context growing again (#2).
- Speaker locking in real-time voice (#1).
- How far can automated hill-climbing go before you need human-written evals? (#6)

## Related categories
[[Agentic Engineering Practice]] · [[Agent Design Pitfalls & Perception]] · [[Evaluating Shipped Agents]] · [[LLM-as-Judge & Eval Basics]] · [[Small & On-Device Models]] · [[Gemini Multimodal & On-Device]] · [[Durable Agents & Workflows]] · [[GTM & Event-Driven Agents]] · [[Context Graphs & Structured Retrieval]] · [[Open RAG & Personalization]]
