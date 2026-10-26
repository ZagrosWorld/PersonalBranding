---
title: "Posts: Spec-driven development"
note: "[[notes/spec-driven-development]]"
research: "[[research/spec-driven-development]]"
pillars: [evals-and-reliability, leading-an-ai-team]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Spec-driven development

Credit line: *Idea from IBM Technology's "Spec-Driven Development: AI Assisted Coding Explained": https://www.youtube.com/watch?v=mViFYTwWvcM*

## LinkedIn

**Hook options**
1. Vibe coding asks the model to guess. Spec-driven development tells it what you want.
2. Run the same prompt 100 times, get 100 apps. That's the case for specs.
3. The new core AI engineering skill isn't prompting. It's writing a spec.

**Post (≈208 words)**

> Vibe coding asks the model to guess. Spec-driven development tells it what you want.
>
> IBM Technology lays out the difference:
>
> Vibe coding: prompt for an implementation, look at the code, re-prompt, repeat. Great for a prototype. But run it 100 times and you might get 100 different apps, and no one can explain why the model chose what it did.
>
> Spec-driven development: prompt for behavior and constraints. That becomes requirements. You approve them. They become a design with to-dos. You approve that. Only then does the agent write code, and the tests come from the spec.
>
> Example: a /login feature spec says POST endpoint, user and pass fields, a failure code when the username is missing, and a test that valid credentials return 200. The agent has much less to guess.
>
> This isn't theory any more. GitHub released Spec Kit in September 2025 with the same flow: specify, plan, tasks, implement.
>
> And a reason to care: METR's 2025 trial found experienced developers were 19% slower with AI tools while expecting to be 24% faster. Structure is how you find out what's actually working.
>
> [FILL: how your team writes specs for agent work today]
>
> Vibe or spec, which do you use for production?
>
> Video: https://www.youtube.com/watch?v=mViFYTwWvcM

**Hashtags:** #SpecDrivenDevelopment #AICoding #SoftwareEngineering #AIAgents

## X single post

**Hook options**
1. Vibe coding: the model guesses. Spec coding: you decide.
2. Prompt for behavior, not implementation.

**Post (245 chars)**
> Spec-driven development in one line: prompt for behavior and constraints, approve the requirements and design, then let the agent code.
> Vibe coding for prototypes, specs for production.
> IBM Technology: https://www.youtube.com/watch?v=mViFYTwWvcM

## X thread (6 posts)

**Hook options**
1. Vibe coding vs spec-driven development. 🧵
2. Why your AI coding agent needs a spec. 🧵

1/ Vibe coding vs spec-driven development, in 6 posts. 🧵

2/ Vibe coding: prompt, look at code, re-prompt. Fast for prototypes. But the same prompt can give a different app every time.

3/ Spec-driven: prompt for behavior and constraints → requirements → approve → design + to-dos → approve → code.

4/ Example: /login spec = POST endpoint, user + pass fields, failure code if missing, test: valid creds → 200.

5/ GitHub's Spec Kit (Sep 2025) uses the same flow: specify, plan, tasks, implement.

6/ Vibe for prototypes. Specs for production.
Video: https://www.youtube.com/watch?v=mViFYTwWvcM

**Hashtags (X):** #AICoding #SpecDrivenDevelopment

## Visual suggestion
Two lanes: a tangled loop labelled 'vibe' vs a straight line with two approval gates labelled 'spec'.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
