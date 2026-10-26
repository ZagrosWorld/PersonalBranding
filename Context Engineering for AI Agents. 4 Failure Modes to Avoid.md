
ref: https://www.youtube.com/watch?v=BwXremQ-i6I

0:00

Context windows have grown from, well, a few thousand tokens to, well a lot bigger, like a million or more.

0:11

And that's room for more stuff, more instructions, tool results, docs, you name it.

0:16

So, if we think about AI agents,

0:21

and we give them access to this big old context window, well, they should probably be get, getting better at long running tasks, shouldn't they?

0:33

I mean, the more context, the better job they can do.

0:36

Well, a recent study looked at 18 frontier models and it turned out that they all got less reliable as the context window got bigger.

## Context Rot: Why AI Models Become Less Reliable Over Time

0:46

Researchers have taken to giving this thing a name, and that is context rot.

0:52

The more tokens in the window, the less reliably the model uses any of them.

0:58

And this is the problem that context engineering is there to solve.

## What Is Context Engineering and Why Does It Matter?

1:05

Context engineering is deciding what actually goes into this context window at each step of an agent's run.

1:12

Now there are many ways an agent context can go wrong and I'm going to cover four of them,

1:19

the four failure modes that you can encounter when working with these big context windows.

1:27

And because I feel nice, I will also suggest how to fix each one.

1:31

And the funny thing about those fixes is they involve deliberately throwing away information.

1:38

So how does an agent get better by holding less context?

1:44

Well, to answer that, we should first take a look at what's actually filling up these giant context windows.

## Inside an AI Agent’s Context Window: What’s Taking Up Space?

1:50

So let's say an AI agent was given the job to migrate an aging code base over to a new database driver.

1:58

So I'm talking about here, we are building a migration AI agent.

2:04

Now, at the beginning of the context window, the first thing most likely in here, is the system prompt.

2:13

That's the standing instructions for how the agent operates in general.

2:18

Now the agent task itself, that will also be stored in here as well, just as a prompt on its own.

2:26

And it might not be very big, it might only be a couple of lines.

2:30

Then, many agent harnesses also pull in a bunch of project instructions.

2:36

Now these are things like an agents.md file explaining how this particular project is built.

2:42

Then after that, we might have some tool definitions, a description of every tool the agent can call.

2:51

And from here on in, the context window turns into a bit of a running log.

2:57

So we're going to have a message history here.

3:01

This is every step the, the agent has taken.

3:05

And, after let's say an hour of running, well, this could get pretty big.

3:10

That's going to be a lot of steps.

3:11

And then the biggest band is probably the tool results that we store here.

3:17

Which is things like file contents and test output and error logs and schema dumps.

3:22

So, the job description, the prompt, is a few lines near the front and pretty much everything else is the stuff that the agent kind of piles up along the way.

3:33

Oh, and buried in this as well, there happens to be a note.

3:40

This is a note the agent wrote itself, it says that the new driver retries failed connections automatically, so the old retry code can be deleted.

3:49

So the note just basically says, "Hey, don't bother with writing any retry codes." Why do I mention that?

3:57

We'll come back to that.

3:58

Anyway, why is a full context window a problem?

4:03

Well, a model doesn't look things up in its context the way a database looks up a row.

4:09

Every token in the window is competing for a finite amount of attention.

4:16

Essentially, an attention budget, and to me, this is kind of the crux of it.

4:22

The window might hold a million tokens, but the attention spread across those tokens is finite.

4:31

Now, what about those failure modes?

4:34

Let's start with the first one.

## Context Poisoning: When Bad Information Becomes ‘Truth’

4:35

Number one, that is context poisoning.

4:40

So I cryptically mentioned the agent wrote itself a note about the new driver retrying failed connections automatically.

4:47

Well it turns out that that note, is completely wrong.

4:50

The agent shouldn't have done this.

4:52

It basically skimmed the driver's documentation, it misread it and then it's written down a false conclusion and that's all poisoning is.

5:00

A mistake gets into this context window somewhere and then gets treated as fact because to the AI model, its own notes, they look like the ground truth.

5:12

So, file after file our agent has been deleting perfectly good retry code.

5:17

Next, number two.

## Context Distraction: How Long Histories Derail Agent Performance

5:20

That is context distraction.

5:23

This is where the sheer size of the history starts steering the agent.

5:29

Now, a language model at its heart is just a pattern continuation machine.

5:34

And when the context holds at, say, an hour of an agent's own past actions,

5:39

that history becomes pretty much the strongest pattern around, stronger than the reasoning it picked up in training.

5:46

So...

5:47

instead of asking what the job needs next, the model might drift into doing more of what is already done in this message history.

5:55

Agents in this state can get stuck just kind of going over old ground.

6:00

What about number three?

## Context Confusion: Why Too Many Tools Hurt AI Accuracy

6:03

And that is context confusion.

6:05

And this one comes from the tools.

6:09

Our agent here is wired into quite a lot of stuff.

6:12

There's probably some amount of version control here.

6:16

It might be access to a database console, maybe it also is logging tickets into a ticketing system.

6:26

And each of these tool definitions is in the window, whether it actually gets used or not.

6:33

And having more of them makes choosing the right tool a bit harder.

6:37

And in one benchmark, a model failed a task when it was offered 46 tools, but it then passed the very same task, when it was only offered 19 tools.

6:47

That is tall sprawl at work.

6:52

Okay, number four.

## Context Clash: When Conflicting Information Breaks Reasoning

6:55

That is context clash, which is when the window contains information that disagrees with itself.

7:02

So take that note with the bad information.

7:05

At some point, our agent is gonna see that no retries are happening, and it's gonna figure out that that note was wrong.

7:11

And it will probably make a note of that into its message history as well.

7:15

But the problem then, is we now have both versions sitting in the window that are presenting conflicting information.

7:22

So these are four different ways a context window can go bad.

7:28

All right. So what about some potential fixes?

## 4 Context Engineering Fixes: Validate, Compact, Curate & Prune

7:32

Well, for poisoning, one of the fixes is to ...validate.

7:40

Before a conclusion gets written down into this context window, check it against something real.

7:46

So one quick connection test and our agent would never have written this new retry code note.

7:53

What about...

7:54

distraction?

7:55

Well, the fix there is really to compact.

8:00

When the history gets really, really long, the agent can summarize it,

8:06

which is to say it throws the full log away and starts again from the summary, a shortened version of what was in this message history in the window.

8:15

Now, compaction is lossy.

8:17

A summary of the summary can start to drift like a photocopy of a photocopy.

8:22

Consider moving as much out of the context window as possible and put them into permanent files instead.

8:32

Detailed information can be retained in those files, and then it can be pulled into the context window only when it's actually needed.

8:41

All right, what about context confusion?

8:44

Well, that is a curation problem.

8:46

So the fix is to ... curate.

8:49

The agent doesn't need 46 tools for database migration,

8:55

so just give it the handful that the job calls for and then it can always go and fetch others if it actually needs them.

9:02

Then finally context clash, well the fix there can be to prune.

9:09

So when information gets superseded, just delete the old version, rather than leaving both in the window.

9:16

We could have deleted this guy entirely.

9:19

Or go further and start a fresh window, just restating the current corrected state of the job, and leave the poison stuff behind.

9:28

So if a false conclusion gets saved, that's poisoning.

9:32

So you can validate if the history has taken over, that's distraction, so compact, if the agent has more tools than the task needs, that's confusion, so curate.

9:43

And if the context disagrees with itself, that is a clash, and the fix is prune.

## The Key Lesson: Why AI Agents Often Perform Better with Less Context

9:50

And all four fixes work by throwing something away.

9:54

An agent can get better at long tasks, by holding less.

9:59

Now I'd love to know how you keep an agent's context lean, do you have your own context-engineering fixes?

10:07

Let me know in the comments!