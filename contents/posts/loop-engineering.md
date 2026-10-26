---
title: "Posts: Loop engineering"
note: "[[notes/loop-engineering]]"
research: "[[research/loop-engineering]]"
pillars: [evals-and-reliability, leading-an-ai-team]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Loop engineering

Credit line: *Idea from IBM Technology's "What Is Loop Engineering?": https://www.youtube.com/watch?v=DQBqh6gcx7U*

## LinkedIn

**Hook options**
1. Prompt engineering writes prompts. Loop engineering builds the thing that writes them.
2. An agent fixed the failing test by relaxing discount validation. Tests passed. The business lost.
3. People accepted wrong AI answers about 80% of the time in a 2026 study. That's why loops need humans.

**Post (≈198 words)**

> Prompt engineering writes prompts. Loop engineering builds the system that writes them.
>
> IBM Technology describes the loop: goal → act → observe → adjust → repeat. Around it you build:
> → Triggers: a nightly cron job, or a hook when a PR opens
> → Context control: compaction, skills loaded on demand
> → A 'spine': state files recording what worked
> → Tools: MCP or APIs
> → A checker subagent with its own context
>
> The goal has to be verifiable. 'Make checkout faster' never ends. 'Every checkout unit test passes' does.
>
> The part I care about as a lead is the human role. The video names four risks:
> 1. Unverified code
> 2. Comprehension debt: more code than anyone understands
> 3. Intent debt: the agent passes tests by relaxing discount validation, which is good for the tests and bad for revenue
> 4. Cognitive surrender: 'the AI did it, so it's right'
>
> That last one has data now. In a 2026 Wharton study, people who consulted a chatbot accepted its wrong answers about 80% of the time.
>
> So the human writes the goal, writes the intent down, and reads the output.
>
> [FILL: how your team reviews agent output]
>
> What's the stop condition on your loops?
>
> Video: https://www.youtube.com/watch?v=DQBqh6gcx7U

**Hashtags:** #AIAgents #LoopEngineering #AIEngineering #Leadership

## X single post

**Hook options**
1. 'Make it faster' is not a goal an agent can finish.
2. Intent debt: the tests pass and the business loses.

**Post (232 chars)**
> Loop engineering rule: give the agent a goal it can verify.
> 'Make checkout faster' never ends.
> 'Every checkout unit test passes' does.
> Then keep a human reading the output.
> IBM Technology: https://www.youtube.com/watch?v=DQBqh6gcx7U

## X thread (7 posts)

**Hook options**
1. Loop engineering in 7 posts. 🧵
2. The new prompt engineering is loop engineering. 🧵

1/ Loop engineering, explained in 7 posts. 🧵

2/ The loop: goal → act → observe → adjust → repeat. The agent writes its own next prompt.

3/ The goal must be verifiable. 'Make checkout faster' loops forever. 'Every checkout test passes' has a stop condition.

4/ Around the loop: triggers (cron, hooks), context control, a state file 'spine', tools via MCP, and a checker subagent.

5/ Risk: intent debt. The agent relaxes discount-code validation, tests pass, revenue drops. Write the intent where the agent can read it.

6/ Risk: cognitive surrender. A 2026 Wharton study: people accepted wrong AI answers about 80% of the time.

7/ The human writes the goal, writes the intent, reads the output.
https://www.youtube.com/watch?v=DQBqh6gcx7U

**Hashtags (X):** #AIAgents #AI

## Visual suggestion
A circular loop diagram (goal, act, observe, adjust) with a trigger arrow in, a state cylinder in the middle and a human figure at the 'observe' step.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
