---
title: "Posts: Agent skills best practices"
note: "[[notes/agent-skills-best-practices]]"
research: "[[research/agent-skills-best-practices]]"
pillars: [evals-and-reliability, demo-vs-production]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Agent skills best practices

Credit line: *Idea from IBM Technology's "5 Agent Skills Best Practices": https://www.youtube.com/watch?v=qYNs80FKIVc*

## LinkedIn

**Hook options**
1. The most valuable part of an agent skill is the gotchas section.
2. You can't test your way to trust. Take the guess out of the loop.
3. 36.82% of public agent skills had a security flaw in one audit. Read before you run.

**Post (≈210 words)**

> The most valuable part of an agent skill is the gotchas section.
>
> IBM Technology has a short video with five practices for skills (the SKILL.md folders that teach an agent your way of doing a job):
>
> 1. The description is the trigger. Say what it does and when to use it. Models under-trigger, so be a bit pushy.
> 2. Build from real expertise. Do the task by hand once, or mine old runbooks and PR comments. Don't let the model write generic mush.
> 3. Stay lean. Under about 500 lines. Move detail into reference files the agent opens only when needed.
> 4. Script the fragile steps. Their compliance report totals kept breaking until the math moved into a script.
> 5. Vet skills from strangers. A skill can run code with your files and keys.
>
> On point 5: Snyk's February 2026 ToxicSkills audit scanned 3,984 public skills. 36.82% had at least one flaw and 13.4% had critical issues, including 76 confirmed malicious payloads.
>
> The line I keep: you can't test your way to trust. For steps that must be right, take the guess out of the loop.
>
> [FILL: a skill you built and the gotcha that made it work]
>
> What's in your gotchas list?
>
> Video: https://www.youtube.com/watch?v=qYNs80FKIVc

**Hashtags:** #AIAgents #AgentSkills #AIEngineering #AISecurity

## X single post

**Hook options**
1. Fragile step? Write code, not instructions.
2. The best section in a SKILL.md is the gotchas.

**Post (260 chars)**
> Agent skills rule I'm keeping: match how prescriptive you are to how fragile the step is.
> Loose step: instructions. Fragile step: a script.
> And vet skills: Snyk found 13.4% of 3,984 public skills had critical issues.
> https://www.youtube.com/watch?v=qYNs80FKIVc

## X thread (7 posts)

**Hook options**
1. 5 agent skills best practices. 🧵
2. How to write a SKILL.md that actually works. 🧵

1/ 5 agent skills best practices, from IBM Technology. 🧵

2/ The description is the trigger. At startup the agent sees only name + description. Say what it does and when. Be a bit pushy; models under-trigger.

3/ Build from real expertise. Do the task once by hand or mine runbooks. The gotchas section is the most valuable part.

4/ Stay lean. Spec says SKILL.md under 500 lines, body under ~5,000 tokens. Move the rest to references/.

5/ Script fragile steps. Loose step: instructions. Fragile step: code. You can't test your way to trust.

6/ Vet skills before running them. Snyk's ToxicSkills audit: 36.82% of 3,984 skills had a flaw, 13.4% critical.

7/ Video: https://www.youtube.com/watch?v=qYNs80FKIVc
Spec: https://agentskills.io/specification

**Hashtags (X):** #AIAgents #AgentSkills

## Visual suggestion
A skill folder tree (SKILL.md, references/, scripts/) with five numbered callouts for the five practices, and a red shield on the folder for 'vet before running'.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
