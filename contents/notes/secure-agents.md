---
title: "Note: Securing AI agents"
source: "[[sources/secure-agents]]"
video: https://www.youtube.com/watch?v=UMYtqHptYvA
channel: IBM Technology
category: "[[book/chapters/08-secure-agents]]"
pillars: [demo-vs-production, evals-and-reliability, leading-an-ai-team]
tags: [agent-security, mcp, least-privilege, prompt-injection, non-human-identity, ai-gateway, adlc]
---

# Secure agents: least privilege, unique identities, a gateway, and continuous monitoring

#agentsecurity #mcp #leastprivilege #promptinjection #nonhumanidentity #aigateway #adlc

**Chapter:** [[book/chapters/08-secure-agents]] · **Pillars:** demo vs production, evals and reliability, leading an ai team
**Related:** [[notes/agent-operating-system]] · [[notes/agent-skills-best-practices]] · [[notes/problem-with-jev]] · [[research/secure-agents]] · [[posts/secure-agents]]

## Summary
A walkthrough of the IBM and Anthropic-verified guide to architecting secure enterprise agents with MCP. Agents shift us from deterministic to probabilistic, from static to adaptive, and from code-first to evaluation-first, so they need an agent development lifecycle (plan, code, test, debug, deploy, monitor) run DevSecOps-style. Threats: a bigger attack surface (the AI and MCP), excessive agency, self-escalated privileges, data leakage, prompt injection, attack amplification, compliance drift. Controls: constrained, permissioned (role- and risk-based access), sandboxed. Principles: acceptable agency, known interoperability, secure by design, business alignment, least privilege, human in the loop. Framework: unique non-human identities with just-in-time access and audit; an AI firewall/gateway in front of both the model and MCP calls (prompt injection, DLP); real-time detection plus threat hunting; risk assessment; and monitoring for configuration and model drift.

## Key ideas
- **Three shifts:** deterministic → probabilistic, static → adaptive, code-first → evaluation-first.
- **ADLC + DevSecOps:** security at the beginning, middle and end.
- **Threats:** attack surface, excessive agency, privilege escalation, data leakage, prompt injection, attack amplification, compliance drift.
- **Non-human identities:** unique credentials per agent, just-in-time access, no shared secrets.
- **Gateway pattern:** one proxy in front of the LLM and MCP for injection detection and DLP.
- **Detect + hunt:** alarms on abnormal access plus hypothesis-driven threat hunting; watch for drift.

## Diagrams
```mermaid
flowchart LR
  U[User] --> GW[AI gateway: policy, injection, DLP]
  GW --> AG[Agent: unique identity, JIT access, RBAC]
  AG --> GW2[Gateway] --> MCP[MCP tools/services]
  AG -.-> MON[Monitoring, threat hunting, drift checks]
  MON -.-> H[Human oversight]
```

## Notable quotes
- "an agent is going to extend our attack surface" [▶ 4:01](https://www.youtube.com/watch?v=UMYtqHptYvA&t=241s)
- "Agents shouldn't be sharing credentials" [▶ 8:55](https://www.youtube.com/watch?v=UMYtqHptYvA&t=535s)
- "It's never been more important than it is now" [▶ 8:08](https://www.youtube.com/watch?v=UMYtqHptYvA&t=488s)

## Mahdi's angle (needs [FILL])
- Do your agents have their own identities today, or do they borrow a human's token? [FILL]

Source: [[sources/secure-agents]] · Back to [[book/outline]]
