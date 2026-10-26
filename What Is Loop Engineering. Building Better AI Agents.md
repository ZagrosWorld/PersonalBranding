
ref: https://www.youtube.com/watch?v=DQBqh6gcx7U&t=3s

0:00

Loop engineering is a term that's related to working with AI agents, and it's kind of like the

0:05

the newer, cooler version of prompt engineering. But with prompt engineering, that's all about

0:12

writing the one, perfect, ultimate prompt and then sending that

0:19

prompt to a large language model. Then the model comes back

0:25

with a response and you need to write the next perfect prompt, and so forth. Now,

0:32

loop engineering is the practice of designing a system that does all that prompting work for you.

0:39

So what loop engineering does is it takes a prompt and sends it

0:45

to an AI agent. Then loop engineering checks the agent's

0:52

work and prompts it again. So we go back and forth, back and forth like this, looping until we're done.

0:58

But we're not having to manually engineer every prompt. That's the job of loop engineering.

1:05

There's minimal human intervention. Although, we'll be coming back to the the word minimal a bit

1:11

later. Anyway. Let's give an agent a job. Let's say there is a checkout

## Build an AI Agent Loop Around a Goal

1:18

service with a bunch of failing unit tests. And the job is to get the failing unit tests

1:24

to stop failing. So for that we're gonna use a loop. Now, the loop

1:31

starts with a goal. In this case get the checkout unit tests to pass.

1:38

Now the AI agent takes an action. That's the next stage

1:46

in the loop. And for a coding agent, that's something like maybe opening a file or editing

1:51

some code. Then, the next stage in the loop is the agent observes

1:57

the output. And the last stop on the loop

2:04

is to adjust based upon that. So if the test went

2:10

green, yay! That one's done. It moves on to the next failing one. And if the test is still red, then

2:17

they would try a different fix. And then it kind of goes back around to the goal. Are we done yet?

2:23

Nope. Okay. Go again. And we keep going around the loop. So, specifying a good

## Define Goals AI Agents Can Actually Verify

2:30

goal is quite important because the goal is going to get evaluated every time the agent goes around

2:37

the loop. It's what decides whether the agent keeps going. So, a goal of "make the checkout

2:44

faster" it's a pretty bad goal in much the same way that "be happier" is a pretty bad New Year's

2:50

resolution. They both have no measurable test, so the agent could go around forever, or it could

2:56

stop after just one pass and declare victory, whereas a goal of "stop when

3:03

every unit test in the checkout sweep passes" is verifiable, so the agent will know for sure when

3:09

it's met. A good goal is specific, with an end condition, a stopping

3:15

condition. So that's the loop. Basically, these four stages. Not much to it, huh?

3:22

Doesn't really seem like we need a whole engineering discipline named after it.

3:28

So, why do we? Well, loop engineering is really what gets built around this

## Engineer Triggers, Schedules & Hooks

3:35

loop. So let's take a look at that. So, something has to kick this loop off. Now, something that

3:40

might kick it off is a schedule or something that could kick it off is

3:47

called a hook. So a schedule is just something simple like run the check out loop every night.

3:53

And a lot of teams would do that with just like a plain old cron job. And then a hook is event-driven,

3:59

meaning the hook is invoked when something specific happens, like a file changing or a or a

4:05

pull request opening. Developers largely use hooks for security and qualities such as to enforce

4:11

policies. Now, every trip around the agentic loop is going to generate something.

## Manage Agent Context, Skills & Persistent State

4:18

going to generate context. Stuff like test output would be

4:25

context or file contents, and context can really start piling up, which can make it hard for an

4:32

agent to focus its attention on the important stuff. So, another engineering

4:38

context, engineering is choosing which pass actually the loop gets to

4:45

see. Now, that could mean that we need to do some operations on this context, like compact it.

4:52

compaction would be one thing we can do. Or we could use the progressive

4:58

disclosure of agent skills, which contain instructions for how to do something, how a

5:04

particular recurring job happens. Now, inside the loop is something that I'm going to

5:11

call a spine. And this is really persistent state. So maybe that's some

5:18

markdown files where the agent writes down what it did and whether it worked. And the information

5:23

stored in the spine can inform future iterations of the loop on what to do, what worked so

5:29

far, and maybe what hasn't worked. Now, for this stage here, the action stage, the agent might need

5:36

to call out to external resources. So it would do that using tool

## Give AI Agents Tools with MCP & APIs

5:43

access. Now that might be using standards like MCP, the

5:50

Model Context Protocol. Or maybe would do tool calling directly with

5:57

APIs. Agents use tools to execute code, to access file systems, to run

6:03

commands in the terminal, to query databases, all that sort of stuff. That's action. The observe

## Use Subagents to Check AI Agent Work

6:10

stage, rather than have the same agent that wrote the code, check the code. Good

6:17

loop engineering brings in a second agent. We can think of that second agent as being

6:23

a sub agent. And that kind of acts as a checker and a coworker to

6:30

farm tasks out to. And the sub agent has its own instructions and its own context and it may be

6:37

powered by a different AI model than the main AI agent before sending its results back again.

6:44

So that's the loop. There's a trigger to start the loop. There's context

6:51

and skills to feed it information. There's a spine to remember what happened.

6:58

There are tools to let it act on tasks, and there are sub agents to verify the

7:04

result, which still leaves the question of what the human is doing.

7:10

While all of this is looping away. All right, so back to minimal human involvement because I said

## Keep Humans Inside Agentic Loops

7:17

loop engineering requires minimal human involvement, compared to prompt engineering,

7:22

because an agent writes its own prompts rather than having a person submit them manually. But

7:29

even a well-built loop with a checker and a sub agent and a spine and all the rest of that, it

7:34

still needs human involvement. A human in the loop approach helps avoid the most dangerous pitfalls

7:41

that can happen with automated code generation And which pitfalls am I

## Avoid Comprehension & Intent Debt

7:49

talking about? Well, I've got four for you, starting with unverified code.

7:55

So a checker sub agent is still just an agent. Human developers are ultimately

8:02

responsible for all shipped code, and that means a real person has to read and verify that code

8:09

And the gap between the total amount of code in a system and the degree to which humans understand

8:15

it... that's known as comprehension debt. As agents write more code and humans check

8:21

less of it, our comprehension, debt is going to keep going up and it can build up pretty fast

8:28

because, well, agents write a lot of code, and if left unmitigated comprehension, debt can be a

8:34

big problem. When human developers need to address urgent production failures, or humans need to

8:40

architect a migration. And there's a... there's another debt as well we can put under pitfalls

8:45

and that is intent debt, an agent can read what a system does, but working

8:52

out why the system does it can be a bit harder, unless that something has been written down

8:58

somewhere, perhaps in an agent.md file. Without that, an agent can make a change that is technically

9:04

sound, but goes against a project's objectives. in our checkout loop example, maybe the agent

9:10

fixes a failing test by, let's say, relaxing the validation on a discount code, which is a

9:16

perfectly good fix as far as the tests are concerned, but a perfectly bad one as far as the

9:21

business's bottom line is concerned. So the human's job here is to write the intent

9:28

down, keep up to date and keep it visible to the AI agent. And then, just a fourth pitfall that I

9:34

want to mention is the rather severe-sounding cognitive surrender. Yeah, we definitely don't want

9:40

that. But it's very easy to do. Offloading work can lead to cognitive surrender when a person just

9:47

blindly accepts whatever came out of the loop. So if the AI did it, I'm sure it's right. Yeah. When

9:53

that happens, comprehension debt is also gonna go up because now nobody is even trying to

9:58

understand the generated AI output. So. Minimal human intervention turns out to

## Define the Human Role in Loop Engineering

10:05

be quite a specific amount of human intervention. So, the human, they need to write the

10:12

goal with the stopping condition. The human needs to write the intent

10:19

where the agent can find it and the human needs to read the output from the

10:25

agent. Loop engineering works best when there's a human in that loop. Are you

10:32

engineering agentic loops in your own work? Let me know in the comments!