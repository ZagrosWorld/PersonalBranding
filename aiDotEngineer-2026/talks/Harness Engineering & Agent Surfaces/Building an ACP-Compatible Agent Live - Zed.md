---
title: "Building an ACP-Compatible Agent Live"
speaker: [Bennet Fenner]
company: Zed
date: 2026-07-08
url: https://www.youtube.com/watch?v=HsxQICTLF84
batch: "Harness Engineering & Agent Surfaces"
format: live coding (~18 min) + short Q&A
tags: [acp, agent-client-protocol, json-rpc, zed, editor-integration, session-updates, tool-calls, fs-proxy, agent-surfaces]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Building an ACP-Compatible Agent Live — Bennet Fenner (Zed)

Coverage (audit 2026-11-07): all 465 caption segments, 0:14–18:05, read end to end from the saved JSON.

## TL;DR
- Every lab ships its own terminal UI (Claude Code, Codex, Gemini CLI). Zed created the **Agent Client Protocol (ACP)**, a JSON-RPC protocol "similar to like MCP or uh LSP", so any agent can plug into any client's UI ([0:45](https://youtu.be/HsxQICTLF84?t=45)).
- Adoption claims: agents through adapters or built-in ACP modes (OpenCode, Cursor CLI), and "up to 40" clients (JetBrains, Obsidian; OpenClaw is both client and agent) ([1:16](https://youtu.be/HsxQICTLF84?t=76)).
- Live demo: he wrapped a minimal TypeScript agent (Anthropic API, read and edit tools, a stateless loop) with the ACP TypeScript SDK. The minimum is `initialize` (protocol version, capabilities), `authenticate` (no-op here), `newSession` (ID plus working directory), `prompt` and `cancel`.
- Streaming uses `session/update` notifications: `agent_message_chunk` for text, plus `tool_call` and `tool_call_update` (status, locations, content, and diffs that the client renders).
- The **file-system proxy** lets the client provide fs capability, so the agent sees *unsaved buffer* changes. A **terminal capability** lets the client manage terminals. He then had the agent add a terminal tool to itself live ("sleep five ls" ran).

## The problem
How can users "bring their agent of choice" to an editor and get a unified interface across all of them ([0:14](https://youtu.be/HsxQICTLF84?t=14))? A bare agent produces output that "you don't see it in the UI" until it emits protocol updates ([10:32](https://youtu.be/HsxQICTLF84?t=632)).

## Solution architecture
```mermaid
sequenceDiagram
  participant C as Client (Zed / JetBrains / Obsidian)
  participant A as ACP agent (TS SDK wrapper)
  participant M as Model API (Anthropic)
  C->>A: initialize (protocol version, capabilities)
  C->>A: session/new (cwd)
  A-->>C: sessionId
  C->>A: session/prompt (content blocks)
  A->>M: messages + tools (stateless)
  M-->>A: text stream / tool_use
  A-->>C: session/update agent_message_chunk
  A-->>C: session/update tool_call (in_progress, locations)
  A->>C: fs/read_text_file (proxied, sees unsaved buffers)
  A-->>C: session/update tool_call_update (completed, content/diff)
  A-->>C: stop reason
```
Transport is standard IO; a remote transport is in progress with JetBrains (Q&A, [17:27](https://youtu.be/HsxQICTLF84?t=1047)).

## Additional source detail (audit)
- **Speaker** ([0:14](https://youtu.be/HsxQICTLF84?t=14)–[0:20](https://youtu.be/HsxQICTLF84?t=20), [2:01](https://youtu.be/HsxQICTLF84?t=121)–[2:10](https://youtu.be/HsxQICTLF84?t=130)): Bennett at Zed, a self-described Rust developer with "basically zero clue about TypeScript".
- **Required methods, precisely** ([4:00](https://youtu.be/HsxQICTLF84?t=240)–[6:40](https://youtu.be/HsxQICTLF84?t=400)): he calls `initialize`, `authenticate` (a no-op because the key comes from an env var), `newSession` and `prompt` the "four minimal things". Cancellation is a "nice to have", though simple. Text-only: the helper ignores non-text content blocks.
- **Zed wiring** ([6:40](https://youtu.be/HsxQICTLF84?t=400)–[7:00](https://youtu.be/HsxQICTLF84?t=420)): no special code. Zed is told an ACP agent exists and how to run it (`node` plus the path to `agent.js`).
- **Debug view walkthrough** ([7:10](https://youtu.be/HsxQICTLF84?t=430)–[7:55](https://youtu.be/HsxQICTLF84?t=475)): before streaming was added, the debug view showed `session/new` → session ID → `prompt` → stop reason, with no tokens in the UI.
- **Session updates as notifications** ([9:00](https://youtu.be/HsxQICTLF84?t=540)–[9:40](https://youtu.be/HsxQICTLF84?t=580)): they aren't request/response and "can happen at any time". Tool-call metadata (title, kind) drives Zed's icons.
- **Edit demo** ([14:00](https://youtu.be/HsxQICTLF84?t=840)–[14:40](https://youtu.be/HsxQICTLF84?t=880)): asking for a "hello world" comment should produce a diff over ACP, but the connection misbehaved ("no time to debug right now").
- **Demo code status** ([16:50](https://youtu.be/HsxQICTLF84?t=1010)–[17:00](https://youtu.be/HsxQICTLF84?t=1020)): the repo was still empty at talk time ("I'm going to upload it in a second").

## Numbers
- Up to 40 ACP clients (his claim). The demo agent took about 15 minutes to build.

## What failed / tried first
- The first version streamed nothing to the UI until the session updates were added.
- On stage, the tool-call output was duplicated ("something is going wrong because everything is duplicated") and the connection misbehaved ([13:39](https://youtu.be/HsxQICTLF84?t=819)).
- "please don't use it in production. It's all agent generated." ([16:48](https://youtu.be/HsxQICTLF84?t=1008))

## Lessons
- Keep the agent loop separate from the UI protocol, so one agent can serve many clients.
- Let the client own the file system and terminals when it has more accurate state (unsaved buffers).
- Send diffs as old text plus new text and let the client render them.
- Zed's ACP debug view helps when developing agents.

## Quotes
- "It's a JSON RPC based protocol." ([0:45](https://youtu.be/HsxQICTLF84?t=45))
- "the model APIs are stateless" ([2:47](https://youtu.be/HsxQICTLF84?t=167))
- "ACP actually proxies the file system" ([12:06](https://youtu.be/HsxQICTLF84?t=726)), as captioned ("MC uh ACP")

## Tools and companies
Zed (Rust editor), ACP (agentclientprotocol.com, open source), ACP TypeScript SDK, Anthropic API / Opus, Claude Code, Codex, Gemini CLI, OpenCode, Cursor CLI, OpenClaw, JetBrains, Obsidian, MCP and LSP (analogies).

## Q&A
- **Diffs?** A diff content type; the agent sends old and new text and Zed does the diffing.
- **Transport?** Standard IO now; a remote transport is coming.

## Our analysis: layered context for Mahdi
- **Reliable AI:** proxying the file system through the client closes a real state gap (unsaved edits) that many agents silently ignore.
- **Software factory:** ACP lets one in-house agent show up in several editors; worth it if the factory exposes interactive agents.
- **Personal brand:** a live, self-extending agent (it added its own terminal tool) is a strong demo format.
- **Founder:** Obsidian supports ACP (his claim). Our Obsidian-based knowledge vault could host a custom note-writing agent.

## Key concepts
[[Agent Client Protocol]] · [[Session updates]] · [[Client capabilities]] · [[File system proxy]] · [[Agent surfaces]]

## Open questions
- How do ACP and MCP coexist inside one agent? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=HsxQICTLF84
- agentclientprotocol.com
