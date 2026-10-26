---
title: "Posts: Securing AI agents"
note: "[[notes/secure-agents]]"
research: "[[research/secure-agents]]"
pillars: [demo-vs-production, evals-and-reliability, leading-an-ai-team]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Securing AI agents

Credit line: *Idea from IBM Technology's "Guide to Architect Secure AI Agents: Best Practices for Safety": https://www.youtube.com/watch?v=UMYtqHptYvA*

## LinkedIn

**Hook options**
1. Your AI agent shouldn't borrow your password.
2. Every new agent extends your attack surface. Plan for it.
3. Least privilege has never mattered more than it does with agents.

**Post (≈210 words)**

> Every agent you deploy extends your attack surface. IBM Technology walks through the IBM and Anthropic guide to securing enterprise agents with MCP. The parts I'd act on first:
>
> 1. Give every agent its own identity
> No shared credentials. Give it just-in-time access that expires, role-based permissions, and an audit trail you can trace back to the agent that misbehaved.
>
> 2. Put a gateway in front of the model and the tools
> The same proxy that checks prompts for injection should check MCP traffic for data leaving the system.
>
> 3. Apply least privilege with a sandbox
> Only the access the job needs, removed as soon as it's done. Excessive agency and self-escalated privileges are on the threat list for a reason.
>
> 4. Monitor, then hunt
> Set alarms for abnormal access or big downloads, plus proactive threat hunting and checks for configuration and model drift.
>
> Two useful outside references:
> • Simon Willison's lethal trifecta: private data + untrusted content + a way to send data out = exfiltration risk.
> • Snyk scanned 3,984 agent skills in Feb 2026 and found 13.4% had critical issues.
>
> The mindset change is evaluation-first, with security built into every stage of the lifecycle.
>
> [FILL: one control your team added before an agent went live]
>
> Video: https://www.youtube.com/watch?v=UMYtqHptYvA

**Hashtags:** #AIAgents #AISecurity #MCP #CyberSecurity

## X single post

**Hook options**
1. Your agent shouldn't borrow your password.
2. Every agent extends your attack surface.

**Post (227 chars)**
> Securing AI agents, short version:
> • unique identity per agent, JIT access
> • gateway in front of LLM + MCP
> • least privilege + sandbox
> • monitor, hunt, watch for drift
> IBM Technology: https://www.youtube.com/watch?v=UMYtqHptYvA

## X thread (6 posts)

**Hook options**
1. How to architect secure AI agents. 🧵
2. Agent security in 6 posts. 🧵

1/ How to architect secure AI agents, from the IBM + Anthropic MCP guide. 🧵

2/ Threats: bigger attack surface (AI + MCP), excessive agency, privilege escalation, data leaks, prompt injection, attack amplification.

3/ Identity: each agent gets unique credentials, just-in-time access, RBAC and an audit trail. No shared secrets.

4/ Gateway: one proxy in front of the model and MCP calls for injection detection and data loss prevention.

5/ Operate: least privilege, sandbox, real-time alarms, threat hunting, drift checks, human oversight.

6/ Design test: Willison's lethal trifecta. Private data + untrusted content + external comms = remove one.
https://www.youtube.com/watch?v=UMYtqHptYvA

**Hashtags (X):** #AISecurity #AIAgents

## Visual suggestion
An agent badge with an expiry timer, standing behind a gateway that filters arrows to an LLM and to MCP tools.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
