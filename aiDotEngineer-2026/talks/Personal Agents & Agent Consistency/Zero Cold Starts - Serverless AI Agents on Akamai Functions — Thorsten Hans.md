---
title: "Zero Cold Starts: Serverless AI Agents on Akamai Functions"
speaker: ["Thorsten Hans"]
company: Akamai (per captions; title gives no company beyond the product name)
date: 2026-10-10
url: https://www.youtube.com/watch?v=Zf_e45GiNCE
batch: "Personal Agents & Agent Consistency"
format: talk (~22 min) with live CLI demos, no Q&A in captions
tags: [webassembly, serverless, edge, spin, mcp-servers, cold-start, akamai-functions, deployment]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# Zero Cold Starts: Serverless AI Agents on Akamai Functions — Thorsten Hans

Captions: "my name is Tossen", a senior developer advocate with "Ecomi" ([0:24](https://youtu.be/Zf_e45GiNCE?t=24)) — i.e. Thorsten, Akamai (spelling per metadata). Caption issues: Echcomi/Ecomi/Echo My/a my(i) = Akamai; "WM time" ([3:52](https://youtu.be/Zf_e45GiNCE?t=232)) = Wasmtime; shortwi/Wesi = WASI; WMCP/wasmcp; "stalling monkey" ([18:49](https://youtu.be/Zf_e45GiNCE?t=1129)) = StarlingMonkey; "Lenode" ([16:56](https://youtu.be/Zf_e45GiNCE?t=1016)) = Linode; "old lama" = Ollama; "Z" = Zed editor; "bite code alliance" ([21:17](https://youtu.be/Zf_e45GiNCE?t=1277)) = Bytecode Alliance. Vendor talk; performance numbers are his demo readings. **Coverage:** all 484 available caption segments (0:01–22:35) read; caption-free 0:01–0:12 and 22:17–22:35 (intro/outro), cause unknown, audio not checked. Terminal screens not seen.

## TL;DR
- Problems with region-bound architectures for agents/MCPs: latency for distant users; container/VM "cold start delay" of seconds to minutes ([1:32](https://youtu.be/Zf_e45GiNCE?t=92)); "overprovisioning" costs money and footprint ([1:50](https://youtu.be/Zf_e45GiNCE?t=110)); higher-level platforms bring "proprietary SDKs" and lock-in ([2:16](https://youtu.be/Zf_e45GiNCE?t=136)).
- Answer: server-side WebAssembly — tiny, portable, fast binaries. Stack = Spin (a vendor-agnostic "CNCF project", [3:28](https://youtu.be/Zf_e45GiNCE?t=208); CLI, runtime on Wasmtime [3:52](https://youtu.be/Zf_e45GiNCE?t=232), language SDKs) + Akamai Functions: cold start per request, on average "less than half a millisecond" ([5:11](https://youtu.be/Zf_e45GiNCE?t=311)); "no terraform to write" ([5:21](https://youtu.be/Zf_e45GiNCE?t=321)); security via the Wasm "sandbox" ([5:32](https://youtu.be/Zf_e45GiNCE?t=332)) — no external access without explicit grants; built-in multi-tenant "key value store" ([5:54](https://youtu.be/Zf_e45GiNCE?t=354)) without credential handling.
- MCP demo: "WMCP" CLI ([6:39](https://youtu.be/Zf_e45GiNCE?t=399)) — write only tools/resources/prompts; OAuth/"OIDC" ([7:07](https://youtu.be/Zf_e45GiNCE?t=427)) etc. composed from components. `wmcp new` (TypeScript), describe tools precisely for humans and LLMs, `make` to a Wasm component, compose (auth skipped for demo), `spin up` on "localhost 3000" ([10:13](https://youtu.be/Zf_e45GiNCE?t=613)), tested with MCP "inspector" ([10:20](https://youtu.be/Zf_e45GiNCE?t=620)).
- Global: Rust "decision lock" (ADR) MCP server ([10:56](https://youtu.be/Zf_e45GiNCE?t=656)) using the KV store — "SQLite" locally ([12:05](https://youtu.be/Zf_e45GiNCE?t=725)), global KV on Akamai. Deploy packages "OCI layers" ([13:14](https://youtu.be/Zf_e45GiNCE?t=794)), regions confirm, health-check "HTTP 200" ([13:45](https://youtu.be/Zf_e45GiNCE?t=825)), generic subdomain; "roughly 60 seconds" ([14:14](https://youtu.be/Zf_e45GiNCE?t=854)). In Zed, "five tools" ([14:37](https://youtu.be/Zf_e45GiNCE?t=877)); client asks permission before the insert tool ([15:05](https://youtu.be/Zf_e45GiNCE?t=905)).
- Agent demo: Spin app with "Verscel" (Vercel) AI SDK ([16:17](https://youtu.be/Zf_e45GiNCE?t=977)), LLM on a "Lenode" GPU instance ([16:56](https://youtu.be/Zf_e45GiNCE?t=1016)), coin/dice tools, step limits. JS compiled with interpreter and "memory snapshot" ([18:22](https://youtu.be/Zf_e45GiNCE?t=1102)); runtime ~10 "megabytes" ([18:51](https://youtu.be/Zf_e45GiNCE?t=1131)). Headers: entry PoP "Santa Clara" ([19:09](https://youtu.be/Zf_e45GiNCE?t=1149)), region LAX; first reading "33 34 milliseconds" ([19:26](https://youtu.be/Zf_e45GiNCE?t=1166)) — then an "internal server error" ([19:40](https://youtu.be/Zf_e45GiNCE?t=1180)), "an user error" ([19:45](https://youtu.be/Zf_e45GiNCE?t=1185)); subsequent full LLM loop "866" ms ([19:53](https://youtu.be/Zf_e45GiNCE?t=1193)), "roughly 820" ms ([20:09](https://youtu.be/Zf_e45GiNCE?t=1209)).
- Takeaways: portability across WASI runtimes; open standards under the "bite code alliance" ([21:17](https://youtu.be/Zf_e45GiNCE?t=1277)); speed; "no ops" ([21:39](https://youtu.be/Zf_e45GiNCE?t=1299)).

## Architecture
```mermaid
flowchart LR
  DEV[Developer code Rust TS Python] --> SPIN[Spin build to Wasm component]
  WM[wasmcp auth and protocol components] --> SPIN
  SPIN --> DEP[Deploy OCI layers to all regions]
  DEP --> HC[Health check HTTP 200 then subdomain]
  CL[MCP client or user] --> POP[Nearest edge PoP]
  POP --> FN[Akamai Function cold start per request]
  FN --> KV[Global key value store]
  FN --> LLM[LLM on Linode GPU]
```

## Evidence
- Demo readings: <0.5 ms cold start (vendor average), ~60 s global deploy, ~820–866 ms full agent loop. The 33–34 ms reading was followed by an error, so its meaning is unclear.

## Lessons
- For MCP servers, separate business logic from auth/protocol plumbing; per-request instantiation with explicit capability grants.

## Quotes
- "no terraform to write," ([5:21](https://youtu.be/Zf_e45GiNCE?t=321))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: Wasm components as composable, sandboxed units fit the factory theme; the explicit-grant sandbox echoes the Docker zero-credentials talk.
- Reliable AI: latency claims are vendor demo figures, not benchmarks.

## Key concepts
[[WebAssembly on the server]] · [[Spin]] · [[Cold starts]] · [[Edge-native architecture]] · [[MCP servers]] · [[WASI]] · [[Capability-based security]]

## Open questions
- How do stateful, long-running agent sessions fit per-request instantiation?

## References
- Talk: https://www.youtube.com/watch?v=Zf_e45GiNCE
