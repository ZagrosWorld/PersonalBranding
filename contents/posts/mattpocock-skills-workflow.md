---
title: "Posts: Pocock skills workflow"
note: "[[notes/mattpocock-skills-workflow]]"
research: "[[research/mattpocock-skills-workflow]]"
pillars: [demo-vs-production, evals-and-reliability, leading-an-ai-team]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Pocock skills workflow

Credit line: *Idea from Matt Pocock's "Matt Pocock's skills: the full workflow": https://www.youtube.com/watch?v=M6mYodf0dJM*

## LinkedIn

**Hook options**
1. An AI coding workflow in five verbs: grill, spec, ticket, implement, review.
2. Your agent gets dumber as its context fills. Plan your tickets around that.
3. The spec is the destination. Tickets are the route.

**Post (≈208 words)**

> Matt Pocock shared the full workflow behind his open skills repo. It is the clearest end-to-end AI coding loop I've seen, and it fits on one screen.
>
> 1. Grill
> A grill-with-docs skill interviews you about the idea until you and the agent share an understanding. His sessions often run about 20 questions.
>
> 2. Decide the size
> Small work goes straight to implement. Work that needs several sessions goes to a spec (where we're going) and tickets (how we get there).
>
> 3. Size tickets to the context window
> He treats about 140k tokens as the edge of the model's "smart zone". Each ticket should fit inside one. Clear context between tickets. That is his rule of thumb, but Chroma's 2025 study of 18 models found performance consistently degrades as input grows.
>
> 4. Review against the spec
> The implement step runs type checks and the build, then a code-review skill in subagents. It checks the work against the original spec and your repo's standards. Subagents matter because the main agent already wrote the code.
>
> Setup is one install with Vercel's skills CLI, plus a setup skill that picks your issue tracker and domain docs.
>
> How I'd adapt it for my team: [FILL]
>
> Credit: Matt Pocock, skills workflow video.

**Hashtags:** ['#AICoding', '#AgentSkills', '#DeveloperWorkflow', '#ClaudeCode', '#AIEngineering']

## X single post

**Hook options**
1. Grill, spec, ticket, implement, review.
2. Size every ticket to the model's smart zone.

**Post (243 chars)**
> Matt Pocock's AI coding loop:
> 
> grill-with-docs to align
> to-spec for the destination
> to-tickets for the route, one context window each
> implement, clearing context between tickets
> code review in subagents against the spec
> 
> Simple and repeatable.

## X thread (7 posts)

**Hook options**
1. A full AI coding workflow in 7 posts.
2. How to stop long agent sessions from getting dumb.

1/ Matt Pocock walked through the workflow behind his skills repo. It is a clean loop worth copying. Here it is.

2/ Setup: install with Vercel's skills CLI (npx skills add), choose project scope for teams, then run a setup skill for issue tracker, triage labels and domain docs.

3/ Step 1, grill-with-docs: the agent interviews you until you share an understanding. No plan mode needed. The answers become the plan.

4/ Step 2, fork: small work goes straight to implement. Multi-session work goes to-spec (the destination) and to-tickets (the route).

5/ Step 3, size tickets to the smart zone. He sees models degrade above about 140k tokens. Chroma's 2025 study of 18 models also found quality drops as input grows.

6/ Step 4, implement one ticket at a time, clearing context between them. Then type checks, build, and a code-review skill.

7/ Code review runs in subagents and checks against the spec and your standards, since the main agent already wrote the code. Source: Matt Pocock's skills workflow video.

**Hashtags (X):** ['#AICoding', '#AgentSkills']

## Visual suggestion
A horizontal pipeline: grill -> spec -> tickets -> implement (loop with 'clear context') -> review, with a context gauge marking 140k as the smart-zone edge.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
