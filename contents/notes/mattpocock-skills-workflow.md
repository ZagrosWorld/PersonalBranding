---
title: "Note: Pocock skills workflow"
source: "[[sources/mattpocock-skills-workflow]]"
video: https://www.youtube.com/watch?v=M6mYodf0dJM
channel: Matt Pocock
category: "[[book/chapters/12-end-to-end-ai-coding-workflow]]"
pillars: [demo-vs-production, evals-and-reliability, leading-an-ai-team]
tags: [agent-skills, ai-coding-workflow, specs-and-tickets, context-window, code-review, claude-code]
---

# Align, spec, ticket, implement, review: one AI coding loop end to end

#agentskills #aicodingworkflow #specsandtickets #contextwindow #codereview #claudecode

**Chapter:** [[book/chapters/12-end-to-end-ai-coding-workflow]] · **Pillars:** demo vs production, evals and reliability, leading an ai team
**Related:** [[notes/spec-driven-development]] · [[notes/agent-skills-best-practices]] · [[notes/codebase-not-ready-for-ai]] · [[notes/deslop-a-codebase]] · [[research/mattpocock-skills-workflow]] · [[posts/mattpocock-skills-workflow]]

## Summary
Matt Pocock walks through his open skills repo end to end. Install with npx skills@latest add mattpocock/skills (Vercel's skills installer), choose project scope for teams, and run a setup skill that configures the issue tracker (GitHub, local markdown, Jira, Linear), triage labels and domain docs (a context.md and ADRs). The default flow: grill-with-docs interviews you until you share an understanding, then either implement directly or, for multi-session work, to-spec (the destination) and to-tickets (the route), each ticket sized to one 'smart zone' of context. He treats about 140k tokens as the point where the model gets noticeably worse. Implement clears context between tickets, then runs type checks, the build and a code-review skill in subagents that checks the work against the spec and your coding standards.

## Key ideas
- Install once, project scope for teams; skills are mostly user-invoked, so context cost is low.
- Setup skill: pick an issue tracker, triage labels and domain docs (context.md, ADRs).
- grill-with-docs: the agent interviews you until you reach a shared understanding.
- Fork: small work goes straight to implement; big work goes to-spec then to-tickets.
- The spec is the destination; tickets are the route.
- Size each ticket to one smart zone; he sees degradation above about 140k tokens.
- Clear context between tickets.
- Code review runs in subagents and checks against the spec and your standards.

## Diagrams
```mermaid
f
```

```mermaid
l
```

```mermaid
o
```

```mermaid
w
```

```mermaid
c
```

```mermaid
h
```

```mermaid
a
```

```mermaid
r
```

```mermaid
t
```

```mermaid

```

```mermaid
L
```

```mermaid
R
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
G
```

```mermaid
[
```

```mermaid
g
```

```mermaid
r
```

```mermaid
i
```

```mermaid
l
```

```mermaid
l
```

```mermaid
-
```

```mermaid
w
```

```mermaid
i
```

```mermaid
t
```

```mermaid
h
```

```mermaid
-
```

```mermaid
d
```

```mermaid
o
```

```mermaid
c
```

```mermaid
s
```

```mermaid
]
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
F
```

```mermaid
{
```

```mermaid
F
```

```mermaid
i
```

```mermaid
t
```

```mermaid
s
```

```mermaid

```

```mermaid
o
```

```mermaid
n
```

```mermaid
e
```

```mermaid

```

```mermaid
s
```

```mermaid
e
```

```mermaid
s
```

```mermaid
s
```

```mermaid
i
```

```mermaid
o
```

```mermaid
n
```

```mermaid
?
```

```mermaid
}
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
F
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid
|
```

```mermaid
y
```

```mermaid
e
```

```mermaid
s
```

```mermaid
|
```

```mermaid

```

```mermaid
I
```

```mermaid
[
```

```mermaid
i
```

```mermaid
m
```

```mermaid
p
```

```mermaid
l
```

```mermaid
e
```

```mermaid
m
```

```mermaid
e
```

```mermaid
n
```

```mermaid
t
```

```mermaid
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
F
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid
|
```

```mermaid
n
```

```mermaid
o
```

```mermaid
|
```

```mermaid

```

```mermaid
S
```

```mermaid
[
```

```mermaid
t
```

```mermaid
o
```

```mermaid
-
```

```mermaid
s
```

```mermaid
p
```

```mermaid
e
```

```mermaid
c
```

```mermaid
:
```

```mermaid

```

```mermaid
d
```

```mermaid
e
```

```mermaid
s
```

```mermaid
t
```

```mermaid
i
```

```mermaid
n
```

```mermaid
a
```

```mermaid
t
```

```mermaid
i
```

```mermaid
o
```

```mermaid
n
```

```mermaid
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
S
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
T
```

```mermaid
[
```

```mermaid
t
```

```mermaid
o
```

```mermaid
-
```

```mermaid
t
```

```mermaid
i
```

```mermaid
c
```

```mermaid
k
```

```mermaid
e
```

```mermaid
t
```

```mermaid
s
```

```mermaid
:
```

```mermaid

```

```mermaid
r
```

```mermaid
o
```

```mermaid
u
```

```mermaid
t
```

```mermaid
e
```

```mermaid
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
T
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
I
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
I
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
C
```

```mermaid
[
```

```mermaid
c
```

```mermaid
l
```

```mermaid
e
```

```mermaid
a
```

```mermaid
r
```

```mermaid

```

```mermaid
c
```

```mermaid
o
```

```mermaid
n
```

```mermaid
t
```

```mermaid
e
```

```mermaid
x
```

```mermaid
t
```

```mermaid

```

```mermaid
p
```

```mermaid
e
```

```mermaid
r
```

```mermaid

```

```mermaid
t
```

```mermaid
i
```

```mermaid
c
```

```mermaid
k
```

```mermaid
e
```

```mermaid
t
```

```mermaid
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
C
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
I
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
I
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
V
```

```mermaid
[
```

```mermaid
t
```

```mermaid
y
```

```mermaid
p
```

```mermaid
e
```

```mermaid
c
```

```mermaid
h
```

```mermaid
e
```

```mermaid
c
```

```mermaid
k
```

```mermaid

```

```mermaid
+
```

```mermaid

```

```mermaid
b
```

```mermaid
u
```

```mermaid
i
```

```mermaid
l
```

```mermaid
d
```

```mermaid
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
V
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
R
```

```mermaid
[
```

```mermaid
c
```

```mermaid
o
```

```mermaid
d
```

```mermaid
e
```

```mermaid
-
```

```mermaid
r
```

```mermaid
e
```

```mermaid
v
```

```mermaid
i
```

```mermaid
e
```

```mermaid
w
```

```mermaid

```

```mermaid
s
```

```mermaid
u
```

```mermaid
b
```

```mermaid
a
```

```mermaid
g
```

```mermaid
e
```

```mermaid
n
```

```mermaid
t
```

```mermaid
s
```

```mermaid
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
R
```

```mermaid

```

```mermaid
-
```

```mermaid
-
```

```mermaid
>
```

```mermaid

```

```mermaid
K
```

```mermaid
[
```

```mermaid
c
```

```mermaid
h
```

```mermaid
e
```

```mermaid
c
```

```mermaid
k
```

```mermaid

```

```mermaid
v
```

```mermaid
s
```

```mermaid

```

```mermaid
s
```

```mermaid
p
```

```mermaid
e
```

```mermaid
c
```

```mermaid

```

```mermaid
+
```

```mermaid

```

```mermaid
s
```

```mermaid
t
```

```mermaid
a
```

```mermaid
n
```

```mermaid
d
```

```mermaid
a
```

```mermaid
r
```

```mermaid
d
```

```mermaid
s
```

```mermaid
]
```

## Notable quotes
- "around the 140k mark. I think of that as" [▶ 10:34](https://www.youtube.com/watch?v=M6mYodf0dJM&t=634s)
- "kind of like the smart zone of the LLM." [▶ 10:32](https://www.youtube.com/watch?v=M6mYodf0dJM&t=632s)
- "the final check against the spec. We can" [▶ 14:46](https://www.youtube.com/watch?v=M6mYodf0dJM&t=886s)

## Mahdi's angle (needs [FILL])
- What does your align, spec, implement, review loop look like today? [FILL]
- Where have you seen context length hurt agent quality in your own sessions? [FILL]

Source: [[sources/mattpocock-skills-workflow]] · Back to [[book/outline]]
