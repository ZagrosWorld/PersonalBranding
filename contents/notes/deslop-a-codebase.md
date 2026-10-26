---
title: "Note: Deslop a codebase"
source: "[[sources/deslop-a-codebase]]"
video: https://www.youtube.com/watch?v=3MP8D-mdheA
channel: Matt Pocock
category: "[[book/chapters/11-ai-ready-codebases]]"
pillars: [demo-vs-production, leading-an-ai-team, evals-and-reliability]
tags: [software-entropy, deep-modules, refactoring, agent-skills, seams-and-adapters, legacy-code]
---

# Deslopping a codebase: agents find the opportunities, you make the call

#softwareentropy #deepmodules #refactoring #agentskills #seamsandadapters #legacycode

**Chapter:** [[book/chapters/11-ai-ready-codebases]] · **Pillars:** demo vs production, leading an ai team, evals and reliability
**Related:** [[notes/codebase-not-ready-for-ai]] · [[notes/mattpocock-skills-workflow]] · [[notes/agent-skills-best-practices]] · [[research/deslop-a-codebase]] · [[posts/deslop-a-codebase]]

## Summary
Matt Pocock argues AI has accelerated software entropy, so codebases drift toward a 'ball of mud' faster. He walks through the vocabulary from his improve-codebase-architecture skill: module, interface, implementation, deep vs shallow, seams, adapters (from hexagonal architecture, such as a fake clock in tests), locality for maintainers and leverage for callers. He then runs the skill on his own course video manager codebase (about 1,500 commits, React Router and Effect). The agent proposes deepening opportunities, then a grilling session settles a module shape and interface that can become an issue for an AFK agent. The skill demands judgment: agents are good tactical programmers, the human is the strategic one. Run it every few days; for legacy code, build a test harness around deep modules first.

## Key ideas
- AI accelerates software entropy; code bases fall toward a ball of mud faster.
- A shared vocabulary matters: module, interface, implementation, depth, seam, adapter.
- Locality helps maintainers; leverage helps callers.
- Seams let you swap implementations, such as a fake clock in tests.
- The skill explores, proposes deepening candidates, then grills you on the design.
- Agents are tactical programmers. The human stays the strategic programmer.
- Run the review every couple of days in fast-moving code.
- For legacy code, put a test harness around deep modules before changing anything.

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
T
```

```mermaid
D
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
[
```

```mermaid
R
```

```mermaid
u
```

```mermaid
n
```

```mermaid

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
r
```

```mermaid
o
```

```mermaid
v
```

```mermaid
e
```

```mermaid
-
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
b
```

```mermaid
a
```

```mermaid
s
```

```mermaid
e
```

```mermaid
-
```

```mermaid
a
```

```mermaid
r
```

```mermaid
c
```

```mermaid
h
```

```mermaid
i
```

```mermaid
t
```

```mermaid
e
```

```mermaid
c
```

```mermaid
t
```

```mermaid
u
```

```mermaid
r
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
E
```

```mermaid
[
```

```mermaid
A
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

```

```mermaid
e
```

```mermaid
x
```

```mermaid
p
```

```mermaid
l
```

```mermaid
o
```

```mermaid
r
```

```mermaid
e
```

```mermaid
s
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
d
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
E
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
D
```

```mermaid
e
```

```mermaid
e
```

```mermaid
p
```

```mermaid
e
```

```mermaid
n
```

```mermaid
i
```

```mermaid
n
```

```mermaid
g
```

```mermaid

```

```mermaid
c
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
i
```

```mermaid
d
```

```mermaid
a
```

```mermaid
t
```

```mermaid
e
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
H
```

```mermaid
{
```

```mermaid
H
```

```mermaid
u
```

```mermaid
m
```

```mermaid
a
```

```mermaid
n
```

```mermaid

```

```mermaid
p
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
}
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
H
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
G
```

```mermaid
[
```

```mermaid
G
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
i
```

```mermaid
n
```

```mermaid
g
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
]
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
[
```

```mermaid
P
```

```mermaid
r
```

```mermaid
o
```

```mermaid
p
```

```mermaid
o
```

```mermaid
s
```

```mermaid
e
```

```mermaid
d
```

```mermaid

```

```mermaid
i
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
r
```

```mermaid
f
```

```mermaid
a
```

```mermaid
c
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
D
```

```mermaid
{
```

```mermaid
H
```

```mermaid
u
```

```mermaid
m
```

```mermaid
a
```

```mermaid
n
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
c
```

```mermaid
i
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
}
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
D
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
a
```

```mermaid
p
```

```mermaid
p
```

```mermaid
r
```

```mermaid
o
```

```mermaid
v
```

```mermaid
e
```

```mermaid
|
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
I
```

```mermaid
s
```

```mermaid
s
```

```mermaid
u
```

```mermaid
e
```

```mermaid

```

```mermaid
f
```

```mermaid
o
```

```mermaid
r
```

```mermaid

```

```mermaid
A
```

```mermaid
F
```

```mermaid
K
```

```mermaid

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
]
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
D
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
s
```

```mermaid
e
```

```mermaid
|
```

```mermaid

```

```mermaid
G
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
R
```

```mermaid
[
```

```mermaid
R
```

```mermaid
e
```

```mermaid
f
```

```mermaid
a
```

```mermaid
c
```

```mermaid
t
```

```mermaid
o
```

```mermaid
r
```

```mermaid

```

```mermaid
b
```

```mermaid
e
```

```mermaid
h
```

```mermaid
i
```

```mermaid
n
```

```mermaid
d
```

```mermaid

```

```mermaid
t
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
s
```

```mermaid
]
```

## Notable quotes
- "has simply accelerated software entropy." [▶ 0:06](https://www.youtube.com/watch?v=3MP8D-mdheA&t=6s)
- "codebase. This requires a judgment call" [▶ 9:25](https://www.youtube.com/watch?v=3MP8D-mdheA&t=565s)
- "really good tactical programmers." [▶ 9:32](https://www.youtube.com/watch?v=3MP8D-mdheA&t=572s)

## Mahdi's angle (needs [FILL])
- Where is entropy showing up fastest in your codebase since you started using agents? [FILL]
- Do you run a regular architecture review with an agent? How often? [FILL]

Source: [[sources/deslop-a-codebase]] · Back to [[book/outline]]
