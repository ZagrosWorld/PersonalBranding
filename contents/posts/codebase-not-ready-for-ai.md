---
title: "Posts: Codebase not ready for AI"
note: "[[notes/codebase-not-ready-for-ai]]"
research: "[[research/codebase-not-ready-for-ai]]"
pillars: [demo-vs-production, evals-and-reliability, leading-an-ai-team]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Codebase not ready for AI

Credit line: *Idea from Matt Pocock's "Your codebase is NOT ready for AI": https://www.youtube.com/watch?v=uC44zFz7JSM*

## LinkedIn

**Hook options**
1. Your codebase is a bigger prompt than your prompt.
2. Every AI agent is a new starter with no memory. Is your codebase ready for that?
3. The fix for AI-written mess is a 20-year-old book.

**Post (≈232 words)**

> Your codebase influences what an AI agent writes more than your prompt or your AGENTS.md file does.
>
> Matt Pocock makes this case in a short video, and I agree with the core of it. An agent arrives in your repo with no memory, every session. It is a new starter, and you might spawn twenty of them a day.
>
> New starters struggle in three places:
> 1. Slow feedback. If tests are slow or missing, the agent cannot see what its change broke.
> 2. Poor navigability. If the folder layout does not match how the system works, it reads the wrong files.
> 3. Cognitive load. A web of small, interconnected modules is hard for anyone to hold in their head.
>
> His fix is old: deep modules. Put a lot of behavior behind a simple interface, test at that interface, and let the AI own the inside. You keep the job of designing interfaces and deciding what belongs where. That part still needs taste.
>
> The data points the same way. GitClear found moved (refactored) lines fell from 25% of changes in 2021 to under 10% in 2024, while copy/pasted lines rose from 8.3% to 12.3%. DORA's 2025 report calls AI an amplifier of what is already there.
>
> In my own work: [FILL: one module you reshaped and what happened to agent output]
>
> Credit: Matt Pocock, "Your codebase is NOT ready for AI".

**Hashtags:** ['#AIEngineering', '#SoftwareArchitecture', '#AICoding', '#CleanCode', '#DeveloperProductivity']

## X single post

**Hook options**
1. Your codebase is the strongest prompt you have.
2. AI agents are new starters with amnesia. Design for that.

**Post (237 chars)**
> Your codebase shapes AI output more than your prompt does.
> 
> The agent is a new starter every session. Give it deep modules, simple interfaces and fast tests at the boundary. You design the interfaces. It owns the inside.
> 
> via Matt Pocock

## X thread (6 posts)

**Hook options**
1. Why your codebase is not ready for AI, in 6 posts.
2. The best AI coding upgrade is a 20-year-old idea.

1/ Matt Pocock's claim: your codebase influences AI output more than your prompt or AGENTS.md. I think he is right. A thread on why.

2/ The agent has no memory. Every session it is a new starter in your repo. You may spawn twenty a day. Design for new starters.

3/ A bad codebase costs three ways: slow feedback, poor navigability, and cognitive burnout from a web of small shallow modules.

4/ The fix: deep modules. Lots of behavior behind a simple interface. Tests lock behavior at the interface. The AI owns the implementation inside.

5/ Data agrees. GitClear: refactored (moved) lines fell from 25% of changes in 2021 to under 10% in 2024, while copy/paste rose from 8.3% to 12.3%.

6/ You still design the interfaces and decide what goes where. Taste at the boundaries is the human job. Source: Matt Pocock, 'Your codebase is NOT ready for AI'.

**Hashtags (X):** ['#AICoding', '#SoftwareDesign']

## Visual suggestion
Two diagrams side by side: a tangled web of 20 small boxes vs 6 large boxes with thin labeled interfaces and a test ring around each.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
