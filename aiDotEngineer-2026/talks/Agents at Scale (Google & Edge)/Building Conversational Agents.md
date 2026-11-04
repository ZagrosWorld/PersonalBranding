---
title: "Building Conversational Agents"
speaker: [Thor Schaeff, Philipp Schmid]
company: Google DeepMind
date: 2026-04-30
url: https://www.youtube.com/watch?v=cVzf49yg0D8
batch: "Agents at Scale (Google & Edge)"
format: workshop (~100 min)
tags: [interactions-api, live-api, gemini, voice-agents, caching, websockets]
transcript: youtube-transcript-api (2782 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Building Conversational Agents — Thor Schaeff & Philipp Schmid (Google DeepMind)

## TL;DR
This hands-on workshop covers Google's two agent surfaces. The **Interactions API** is a stateful, server-side-history API launched in beta in December. It "hopefully will succeed Generate Content". Because the server keeps the turn history, implicit cache hits survive, and the speakers report "two to three times better cache rates" for startups. Cached input tokens are "90% cheaper". The **Live API** (Gemini 3.1 Flash Live) is a native-audio websocket model that supports 97 languages in preview and video at one frame per second. You can connect to it through a server proxy or directly from the client with ephemeral tokens. The core lesson: **let the server own the state.** It is simpler code, the cache stays intact, and you can branch and replay turns.

## Speakers & context
- Philipp Schmid and Thor Schaeff work in DeepMind developer relations (Gemini API / AI Studio).
- The audience used free-tier keys through `ai.dev`, which redirects to AI Studio.
- Part 1, Phil: a coding agent built on the Interactions API. Part 2, Thor: a real-time voice and video agent built on the Live API.

## The problem
1. **Client-managed history is fragile and expensive.** With classic chat APIs you resend the whole history on every turn. If you "strip out uh line breaks, remove um certain parts" of that history, you break the implicit cache prefix and pay full price again ([13:41](https://youtu.be/cVzf49yg0D8?t=821)).
2. **Agents ≠ models.** Long-running agents such as Deep Research "does deep research for 10-15 minutes visiting hundreds of sites" ([10:14](https://youtu.be/cVzf49yg0D8?t=614)). They need a different call shape than a single completion.
3. **Voice latency.** A cascaded STT → LLM → TTS pipeline adds latency. Native audio models remove those hops but bring their own session, token and concurrency limits.

## Solution architecture
```mermaid
flowchart LR
  subgraph Part1[Interactions API - coding agent]
    U[User prompt] --> C[Client loop]
    C -- "interactions.create(input, tools, previous_interaction_id)" --> S[(Gemini server<br/>stores history + cache)]
    S -- "output: text | function_call" --> C
    C -- run tool --> T[read_file / write_file / run_command]
    T -- function_result --> C
  end
  subgraph Part2[Live API - voice/video agent]
    B[Browser mic+cam] -- WS audio chunks + 1 fps frames --> P[FastAPI proxy]
    P -- WS --> L[Gemini 3.1 Flash Live]
    B -. "ephemeral token (short-lived)" .-> L
    L -- audio + text 'thinking' events + tool calls --> B
  end
```

## Implementation details
- **One surface for models and agents.** You pick either `model=` or `agent=` (for example Deep Research). "It's very simple to switch between those" (10:14).
- **State.** "Very similar to responses API, you now have a previous interaction ID you can provide, which basically attaches to the existing history, so you can like just send a new input" ([11:40](https://youtu.be/cVzf49yg0D8?t=700)).
- **Retention.** "for free tiers one day, for paid usage is 55 days at the moment" ([44:06](https://youtu.be/cVzf49yg0D8?t=2646)).
- **Coding-agent loop (live coded):**
  - Tools are defined as JSON schemas: `read_file`, `write_file`, and `run_command` (subprocess).
  - The loop keeps calling `interactions.create` with function results until no function call remains.
  - It tracks a global `previous_interaction_id` (25:55).
- **Agent skills for your IDE agent.** Google ships "agent skills for our agents to use". Search for "Gemini API docs coding agents" ([18:00](https://youtu.be/cVzf49yg0D8?t=1080)). This stops Cursor or Antigravity from writing code against outdated SDKs and models.
- **Live API transport options:**
  - Server-to-server proxy (FastAPI ↔ websocket).
  - Client-direct with **ephemeral tokens** ([74:21](https://youtu.be/cVzf49yg0D8?t=4461)), so the API key never reaches the browser.
- **Video input.** "a maximum frame rate of one frame per second … a camera feed … a canvas … your screen share" ([56:01](https://youtu.be/cVzf49yg0D8?t=3361)).
- **Architecture rewrite.** The previous native-audio model (2.5) dates from December. The new one involved "major underlying architecture" work for "ideally lower latency, you know, better scalability" ([49:29](https://youtu.be/cVzf49yg0D8?t=2969)).

## Numbers
| Metric | Value | Source |
|---|---|---|
| Cached input token discount | 90% cheaper | transcript 13:41 |
| Cache-rate gain with server state | 2–3× | transcript 14:03 |
| Interaction retention | 1 day free / 55 days paid | transcript 44:06 |
| Context limit | 1M tokens, then error | transcript 44:22 |
| Live languages | 97 (preview) | transcript 57:41 |
| Max video rate | 1 fps | transcript 56:01 |
| Tokens per frame | ~1,200 | *Gemini-sourced, not in transcript* |
| Session caps 15 min audio / 2 min A+V | *Gemini-sourced; "15 minutes" not found in this sense* |

## What failed / caveats
- **Live demo:** the grounded weather lookup failed. "It looks like I didn't pray to the the demo gods" ([63:39](https://youtu.be/cVzf49yg0D8?t=3819)).
- **Context size:** server state does **not** mean infinite context. "once the Gemini models have a million tokens context, what would happen now if you reach that, you will get an error. But, we are working on context compaction techniques" ([44:22](https://youtu.be/cVzf49yg0D8?t=2662)).
- **Diarization:** an audience member described pranksters in the room saying "delete the file". Speaker-locked recognition is not built in.

## Lessons
1. Let the server own the history. You get less code, unbroken cache prefixes, and branching via `interactions.get` and older IDs.
2. Never edit past turns if you want cache hits. Append only.
3. Give your coding agent the vendor's **skills/MCP docs** so it targets current models.
4. In real-time apps, use ephemeral tokens for client-direct connections and send frames only when the scene changes.

## Q&A
- **Infinite context?** No. The limit is 1M tokens; compaction is still in progress.
- **Can I get old states back?** Yes. Fetch any interaction by its ID and branch from it.
- **Does the Live model "think" out loud?** Thinking arrives as text events on the socket and is not spoken. *(Gemini-sourced)*
- **Vertex AI?** "the interactions API is also coming to Vertex" ([45:16](https://youtu.be/cVzf49yg0D8?t=2716)).

## Verified quotes
> "And cache requests I think are 90% cheaper for the input tokens." — Phil, 13:41

> "we see like two to three times better cache rates from like the the startups using Interactions API today." — Phil, 14:03

> "the Interactions API is a new API we launched in December in beta, which hopefully will succeed Generate Content soon." — Phil, 9:18

## Tools / papers / people
Gemini API, AI Studio (`ai.dev`), Interactions API, Live API, Gemini 3 Flash, Gemini 3.1 Flash Live, Deep Research agent, FastAPI, ephemeral tokens, Antigravity, Cursor, Gemini CLI, Claude Code, Context7, LiveKit / Pipecat (WebRTC partners).

## Open questions
- How will server-side compaction work for agents that run past 1M tokens?
- Will Google offer native WebRTC and speaker locking, or keep relying on partners?

## Related
[[How Google DeepMind Runs Agents at Scale]] · [[Why (Senior) Engineers Struggle to Build AI Agents]] · [[TLMs - Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]
