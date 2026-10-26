---
title: "Note: Codebase not ready for AI"
source: "[[sources/codebase-not-ready-for-ai]]"
video: https://www.youtube.com/watch?v=uC44zFz7JSM
channel: Matt Pocock
category: "[[book/chapters/11-ai-ready-codebases]]"
pillars: [demo-vs-production, evals-and-reliability, leading-an-ai-team]
tags: [deep-modules, codebase-architecture, ai-coding, testing, progressive-disclosure, software-design]
---

# Your codebase shapes AI output more than your prompt does

#deepmodules #codebasearchitecture #aicoding #testing #progressivedisclosure #softwaredesign

**Chapter:** [[book/chapters/11-ai-ready-codebases]] · **Pillars:** demo vs production, evals and reliability, leading an ai team
**Related:** [[notes/deslop-a-codebase]] · [[notes/mattpocock-skills-workflow]] · [[notes/agentic-coding]] · [[notes/spec-driven-development]] · [[research/codebase-not-ready-for-ai]] · [[posts/codebase-not-ready-for-ai]]

## Summary
Matt Pocock argues that the codebase itself is the biggest influence on what an AI agent produces, more than prompts or AGENTS.md. A codebase full of small, interconnected shallow modules is slow to give feedback, hard to navigate and exhausting to hold in your head. The agent arrives with no memory, like a new starter every session, so the fix is a 20-year-old one: deep modules with simple interfaces (from Ousterhout's A Philosophy of Software Design), a file system that matches your mental map, and tests at the module boundary. You design the interfaces and apply taste at the boundaries; the AI owns the implementation inside each 'graybox' module.

## Key ideas
- The codebase is the strongest prompt: it influences output more than AGENTS.md.
- Three costs of a bad codebase: slow feedback, poor navigability, cognitive burnout.
- The agent is a new starter with no memory, and you spawn many of them each day.
- Deep modules: lots of behavior behind a simple interface. Avoid webs of shallow modules.
- Graybox modules: tests lock behavior at the interface, the AI owns the inside.
- Progressive disclosure: put the interface and types at the top of each module folder.
- Think about affected modules and interfaces from the PRD and issue stage onward.
- What works for humans works for AI. This is old practice, not new magic.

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
A
```

```mermaid
[
```

```mermaid
S
```

```mermaid
h
```

```mermaid
a
```

```mermaid
l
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

```

```mermaid
m
```

```mermaid
o
```

```mermaid
d
```

```mermaid
u
```

```mermaid
l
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
w
```

```mermaid
e
```

```mermaid
b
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
|
```

```mermaid
s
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

```

```mermaid
f
```

```mermaid
e
```

```mermaid
e
```

```mermaid
d
```

```mermaid
b
```

```mermaid
a
```

```mermaid
c
```

```mermaid
k
```

```mermaid
|
```

```mermaid

```

```mermaid
X
```

```mermaid
[
```

```mermaid
P
```

```mermaid
o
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
I
```

```mermaid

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
p
```

```mermaid
u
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
A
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
h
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

```

```mermaid
t
```

```mermaid
o
```

```mermaid

```

```mermaid
n
```

```mermaid
a
```

```mermaid
v
```

```mermaid
i
```

```mermaid
g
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
|
```

```mermaid

```

```mermaid
X
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
A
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
b
```

```mermaid
u
```

```mermaid
r
```

```mermaid
n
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
|
```

```mermaid

```

```mermaid
X
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
B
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

```

```mermaid
m
```

```mermaid
o
```

```mermaid
d
```

```mermaid
u
```

```mermaid
l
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
+
```

```mermaid

```

```mermaid
s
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
T
```

```mermaid
[
```

```mermaid
T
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

```

```mermaid
a
```

```mermaid
t
```

```mermaid

```

```mermaid
t
```

```mermaid
h
```

```mermaid
e
```

```mermaid

```

```mermaid
b
```

```mermaid
o
```

```mermaid
u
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
y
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
Y
```

```mermaid
[
```

```mermaid
F
```

```mermaid
a
```

```mermaid
s
```

```mermaid
t
```

```mermaid

```

```mermaid
f
```

```mermaid
e
```

```mermaid
e
```

```mermaid
d
```

```mermaid
b
```

```mermaid
a
```

```mermaid
c
```

```mermaid
k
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
B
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
M
```

```mermaid
[
```

```mermaid
M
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
a
```

```mermaid
l
```

```mermaid

```

```mermaid
m
```

```mermaid
a
```

```mermaid
p
```

```mermaid

```

```mermaid
=
```

```mermaid

```

```mermaid
f
```

```mermaid
i
```

```mermaid
l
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
y
```

```mermaid
s
```

```mermaid
t
```

```mermaid
e
```

```mermaid
m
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
Y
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
Z
```

```mermaid
[
```

```mermaid
B
```

```mermaid
e
```

```mermaid
t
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

```

```mermaid
A
```

```mermaid
I
```

```mermaid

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
p
```

```mermaid
u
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
M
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
Z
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
[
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
i
```

```mermaid
g
```

```mermaid
n
```

```mermaid
s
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
B
```

```mermaid

```

```mermaid

```

```mermaid

```

```mermaid
A
```

```mermaid
I
```

```mermaid
[
```

```mermaid
A
```

```mermaid
I
```

```mermaid
:
```

```mermaid

```

```mermaid
o
```

```mermaid
w
```

```mermaid
n
```

```mermaid
s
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
B
```

## Notable quotes
- "need to apply taste at the boundaries of" [▶ 5:51](https://www.youtube.com/watch?v=uC44zFz7JSM&t=351s)
- "So, what works here for humans" [▶ 6:34](https://www.youtube.com/watch?v=uC44zFz7JSM&t=394s)
- "has are that it's a new starter in your" [▶ 6:46](https://www.youtube.com/watch?v=uC44zFz7JSM&t=406s)

## Mahdi's angle (needs [FILL])
- Which part of your codebase do agents struggle with most, and is it shallow modules? [FILL]
- Have you restructured a module so an agent could work in it? What changed? [FILL]

Source: [[sources/codebase-not-ready-for-ai]] · Back to [[book/outline]]
