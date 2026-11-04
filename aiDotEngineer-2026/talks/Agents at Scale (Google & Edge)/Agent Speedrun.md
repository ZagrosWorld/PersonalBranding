---
title: "Agent Speedrun: idea → production"
speaker: [Elizabeth Fuentes Leone, Sandhya Subramani]
company: AWS
date: 2026-10-11
url: https://www.youtube.com/watch?v=YXiLj4tJt5A
batch: "Agents at Scale (Google & Edge)"
format: workshop (~50 min)
tags: [strands-agents, agentcore, hooks, steering, skills, rate-limit, memory, guardrails]
transcript: youtube-transcript-api (1372 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Agent Speedrun — Elizabeth Fuentes Leone & Sandhya Subramani (AWS)

## TL;DR
This workshop goes from the simplest agent to a production one on AWS:
1. **Strands Agents** is an open-source harness where "you bring your own LLM". It supports MCP and A2A.
2. Tools are `@tool` Python functions for a refund scenario: customer lookup, order history, process refund.
3. **Hooks** add a *rate-limiter* so that "for one user request the number of tools that are being invoked is not more than three".
4. **Skills and steering** add workflow rules (lookup before refund) and a **tone guardrail**: "don't overpromise … don't blame the customer acknowledge the customer's frustration".
5. You deploy to **AgentCore**, which gives runtime sessions of "15 minutes up to 8 hours", memory, a gateway for many MCP tools, and agentic observability.

## The problem
Getting from a "hello world" agent to production requires control. The agent can loop or "go haywire", say the wrong thing to a customer, or need memory and observability beyond one session.

Note: Gemini's summary framed this talk around context windows and memory pointers. That content is **not in the transcript** we have. It may come from slides or a different edition, so it is left out here.

## Solution architecture
```mermaid
flowchart LR
  User --> SA[Strands agent<br/>any LLM provider]
  SA --> T1[get_customer]
  SA --> T2[get_order_history]
  SA --> T3[process_refund]
  H[Hooks<br/>BeforeInvocation: reset counter<br/>BeforeToolCall: block if >3] --> SA
  ST[Steering handlers<br/>workflow order · tone guardrail] --> SA
  SK[Skills] --> SA
  SA --> AC
  subgraph AC[AgentCore]
    RT[Runtime sessions 15 min-8 h]
    MEM[Memory short + long-term]
    GW[Gateway for MCP tools]
    OBS[Agentic observability]
  end
```

## Implementation details
- **Harness.** "Strands agents is an open-source agent harness which means you can you bring your own LLM. You can use any LLM provider" ([1:20](https://youtu.be/YXiLj4tJt5A?t=80)). "it supports MCP protocol. It supports A2A" ([1:50](https://youtu.be/YXiLj4tJt5A?t=110)).
- **Tools.** "a simple tool that's doing a lookup on customers … get order history. The third tool we've got is process refund" ([20:48](https://youtu.be/YXiLj4tJt5A?t=1248)).
- **Hook points.** Approve or cancel before a tool runs, "and then you can even do it after tool execution, before it sends the response" ([27:29](https://youtu.be/YXiLj4tJt5A?t=1649)).
- **Rate-limiter hook.** It hooks into "before invocation and also before tool call … a rate limiter hook which ensures that for one user request the number of tools that are being invoked is not more than three" ([28:40](https://youtu.be/YXiLj4tJt5A?t=1720)). It is a "hard stop … stop it at three" ([29:06](https://youtu.be/YXiLj4tJt5A?t=1746)). Demo output: "it's saying block lookup because it's exceeded the number of times" ([30:57](https://youtu.be/YXiLj4tJt5A?t=1857)).
- **Steering.** Use it "to steer your agent and your LLM and get them to respond in a fashion that we want" ([33:27](https://youtu.be/YXiLj4tJt5A?t=2007)). The tone handler rules are: don't overpromise or guarantee timelines, don't blame the customer, acknowledge frustration ([43:30](https://youtu.be/YXiLj4tJt5A?t=2610)). Messages can be revised before they're sent (41:58).
- **AgentCore runtime.** "sessions and the session can run up to 15 minutes up to 8 hours" ([3:27](https://youtu.be/YXiLj4tJt5A?t=207)). Observability here is "about agentic observability", not RAM ([3:56](https://youtu.be/YXiLj4tJt5A?t=236)).
- **Memory.** Short-term memory is built into the runtime. Long-term memory is for "a memory that can last more than eight hours" ([5:27](https://youtu.be/YXiLj4tJt5A?t=327)), with three memory strategies ([5:46](https://youtu.be/YXiLj4tJt5A?t=346)).
- **Gateway.** "put all these tool of this MCP behind a aent core gateway" ([4:33](https://youtu.be/YXiLj4tJt5A?t=273)).

## Numbers
| Metric | Value | Source |
|---|---|---|
| Max tool calls per request (demo) | 3 | 28:40 |
| Runtime session | 15 min – 8 h | 3:27 |
| Memory types | 3 | 5:46 |

## Caveats
Blocking one tool call does not end the turn, so the model can keep trying. Hard termination needs its own design. *(Gemini-sourced Q&A point)*

## Lessons
1. Put hard budgets in **hooks**, outside the prompt.
2. Encode business order (lookup → refund) and tone as steering handlers.
3. Use managed sessions, memory and observability rather than building your own.

## Verified quotes
> "stop it at three" — 29:06

> "don't blame the customer acknowledge the customer's frustration" — 43:30

## Tools
Strands Agents, Amazon Bedrock, AgentCore (Runtime, Memory, Gateway, Observability), MCP, A2A.

## Related
[[Event-Sourced Agent Harness Using Stream Processors]] · [[How Google DeepMind Runs Agents at Scale]] · [[Document Context Layer for AI Agents]]
