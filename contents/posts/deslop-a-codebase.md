---
title: "Posts: Deslop a codebase"
note: "[[notes/deslop-a-codebase]]"
research: "[[research/deslop-a-codebase]]"
pillars: [demo-vs-production, leading-an-ai-team, evals-and-reliability]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Deslop a codebase

Credit line: *Idea from Matt Pocock's "How to deslop a codebase": https://www.youtube.com/watch?v=3MP8D-mdheA*

## LinkedIn

**Hook options**
1. AI did not create messy code. It made the mess arrive faster.
2. Agents are great tactical programmers. Someone still has to be the strategist.
3. Deslopping a codebase starts with a shared vocabulary.

**Post (≈217 words)**

> AI has made software entropy faster. Code that used to rot over years now rots over months.
>
> Matt Pocock's video on deslopping a codebase is a useful method, not a rant. Three parts I'd take from it:
>
> 1. Agree on words first
> Module, interface, implementation, deep vs shallow, seam, adapter. Locality helps the people maintaining a module. Leverage helps the people calling it. If you and the agent use the same words, the review gets sharper.
>
> 2. Let the agent find, you decide
> His skill explores the code, lists deepening opportunities (in his demo, a rule implemented twice on frontend and backend with an untested seam), then grills you on the new interface. The result is an issue an agent can pick up later.
>
> 3. Keep the strategic role
> His framing: agents are very good tactical programmers. The human stays the strategic one and makes the call on long-term health.
>
> The measured trend backs the urgency. GitClear's 2025 study of 211 million changed lines found copy/pasted lines rose from 8.3% to 12.3% between 2021 and 2024, while moved (refactored) lines dropped from 25% to under 10%.
>
> For legacy code, his advice is to build a test harness around deep modules before changing anything.
>
> What I've seen: [FILL]
>
> Credit: Matt Pocock, "How to deslop a codebase".

**Hashtags:** ['#SoftwareArchitecture', '#AICoding', '#Refactoring', '#TechDebt', '#EngineeringLeadership']

## X single post

**Hook options**
1. AI did not invent slop. It sped up entropy.
2. Agent = tactical programmer. You = strategist.

**Post (215 chars)**
> AI sped up software entropy.
> 
> Matt Pocock's fix: a shared vocabulary (modules, interfaces, seams, depth), an agent that hunts for deepening opportunities, and a human who makes the final call. Run it every few days.

## X thread (6 posts)

**Hook options**
1. How to deslop a codebase, in 6 posts.
2. Your agent can find the mess. It should not decide the fix alone.

1/ Matt Pocock: AI has simply accelerated software entropy. Codebases slide toward a ball of mud faster. His method for pushing back, in brief.

2/ Step 1: shared words. Module, interface, implementation, deep vs shallow, seam, adapter. Locality for maintainers, leverage for callers.

3/ Step 2: an agent skill explores the repo and proposes deepening opportunities, such as one rule implemented twice with an untested seam between.

4/ Step 3: a grilling session. The agent asks design questions, proposes an interface, and the result becomes an issue another agent can pick up.

5/ The point: agents are good tactical programmers. You stay the strategic one. The skill demands judgment, it is not a fire-and-forget job.

6/ Data: GitClear saw copy/pasted lines rise from 8.3% to 12.3% (2021 to 2024) while refactored lines fell from 25% to under 10%. Source video: Matt Pocock, 'How to deslop a codebase'.

**Hashtags (X):** ['#AICoding', '#Refactoring']

## Visual suggestion
A glossary card: module, interface, seam, adapter, depth, locality, leverage, each with a one-line definition and a tiny icon.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
