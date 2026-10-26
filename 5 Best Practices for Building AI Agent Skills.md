
ref: [5 Best Practices for Building AI Agent Skills](https://www.youtube.com/watch?v=qYNs80FKIVc)

0:00

Agent skills are about the simplest way there is to make an AI agent better at a specific job.

0:07

Because they're so simple, they're also really easy to get wrong.

0:10

Yeah, so we are going to cover the five agent skills best practices for building these skills.

0:17

And a quick reminder of what a skill even is.

0:21

It's procedural knowledge handed to an AI agent.

0:25

The model already knows plenty of facts, but what it doesn't know is your particular way of doing a particular job.

0:32

So a skill teaches it that.

0:34

And the format for this, I mean, it's almost comically simple.

0:39

It is basically just a skill dot MD file.

0:44

So MD markdown in a folder.

0:47

But Martin, here's the part that worries me.

0:50

Agent skills are handing a probabilistic model of folder of text and trusting it to run a fragile multi-step job.

0:58

Yeah, and a skill can also contain and run code.

1:04

So in sorting one off the internet means running a random person software on your machine.

1:09

And while there is an open agent skills standard defined at agent skills dot I O.

1:18

These are some of the things we need to consider when creating AI agent skills.

1:23

So Martin, how about we get started with the best practice?

1:26

Number one.

1:26

Let's do it!

1:27

Best practice number one.

## Write Skills That Trigger

1:29

The description is the trigger, by which I mean it's the agent description that decides whether a skill ever actually runs.

1:37

And by description, you mean?

1:40

Every skill.md file like this guy here opens with a bit of YAML so in here we define a name and we also define a description.

1:54

And there on the short side, according to agentskills.io,

1:58

a name can be a maximum of 64 characters, and a description,

2:03

which describes what the skill actually does, is limited to 1,024 characters.

2:11

So I might have, let's say 100 of these skills installed.

2:15

Now the agent can't read all of them at once without filling up its context window.

2:20

So at startup, it just loads the name and the description of each skill.

2:26

And here's where the best practice comes in, right?

2:28

Yeah, yeah.

2:28

So the name and the description need to contain enough

2:32

information by themselves so that the agent knows when to use it.

2:36

So a compliance skill of generates reports might be just a little bit too vague.

2:45

Right, right.

2:45

The fix is to say what the skill does and when the agent should make use of it.

2:51

Give me a good version of the description.

2:54

Ah, this sounds like a bit of a test, but fortunately here is one I made earlier.

3:00

So generates the monthly compliance report from internal

3:03

data used when someone asks for the compliance report or the monthly filing, something like that, it says what the skill does.

3:10

And it also says when the skill should do it.

3:14

I've also heard the description should lean a bit on the pushy side.

3:19

Pushy?

3:21

Models tend to under trigger.

3:23

They might skip a skill they should have used.

3:25

So it's safer to oversell the description a touch rather than undersell it.

3:29

Oh, like LinkedIn posts, got it.

3:32

So that's getting a skill to trigger.

3:35

What goes inside it once it does?

## Build from Real Expertise

3:38

Well, that part's all yours, brief.

3:40

All right.

3:41

Yeah, and this is where a lot of skills go sideways, because the temptation is to just have the LLM write the skill for you.

3:48

Yeah, the first skills I created were all like this.

3:50

I'd say like, hey, AI agent, write me a skill that does X and it generated stuff,

3:56

which honestly, I only glanced at that then call the skill, build a complete success.

4:02

And what you get out of that is very generic mush.

4:05

Handle errors appropriately, validate inputs, stuff the model already knew.

4:11

Which brings us to the best practice number two, build from real expertise.

4:17

Meaning what exactly?

4:19

The whole point of a skill is your specific way of doing a specific job.

4:23

So the content has to come from somewhere the model can't get to on its own.

4:28

And there are two ways to do that.

4:30

One, you walk through the task by hand once and write down what actually worked,

4:35

including the corrections you made along the way.

4:37

Or two, you synthesize it from artifacts you already have, so

4:42

things like old reports, run books, review comments, PR feedback.

4:46

Yeah, and fellow Brit ,Simon Willison, has a line about this.

4:49

He says, keep the domain expertise and let the agent do the routine part.

4:55

That's right.

4:56

And Mr. Willison is absolutely right about this.

4:58

You bring the expertise.

5:00

The model brings the typing.

5:02

And what does this mean for the skill.md body?

5:06

I feel like I've drawn this box a few times already.

5:08

Yes, you have.

5:10

It means the highest value section you can put in the skill body is gotchas.

5:19

Environment-specific facts that defy reasonable assumptions.

5:23

Every time you correct the agent by hand, that correction is a gotcha.

5:27

Write it down.

5:28

Otherwise, you'll be making the same correction next week.

5:31

And the week after.

5:32

Mm-hmm, you're not wrong.

5:34

Now, even when you do all this right, it doesn't always work for the first time around.

5:39

I built a skill for a monthly compliance report from an actual

5:42

real report I had done, which is real expertise, exactly what we're talking about.

5:48

But on the first run, the row totals didn't add up to the common totals.

5:52

So the math was right.

5:54

Yeah, the math was wrong.

5:56

On a compliance report.

5:57

Yeah, but that's the good kind of wrong because it's the kind you can catch.

6:01

We'll come back to this one.

6:02

Point is, a good skilled body gets thorough.

6:06

And thorough, that means it can get...

6:09

really, really long.

6:11

Yeah, and long, as it turns out, gets expensive.

## Spend Context Wisely

6:15

Which brings us to best practice number three, which is spend context wisely.

6:21

At startup, the agent only sees the name and the description, but when it selects a skill, that's when it actually reads the rest.

6:29

So now we take a look at the body of the skill.md file and bring that into context.

6:36

And that context is shared with everything else already in the context window.

6:40

Yeah, every line here in the skill body is now competing for the model's attention, which means the goal is to write left.

6:49

Which feels a little bit in opposition to our last best practice, because

6:53

the more detailed and thorough a skill body is, the better.

6:56

You'd think so, but the model is already smart.

7:00

It knows stuff.

7:00

It knows what a PDF is.

7:02

It knows, what a database migration does.

7:05

So only write down what the agent wouldn't know on its own.

7:08

Stuff that's not already part of the AI model's training data.

7:12

And we can put this into numbers.

7:14

It's recommended to keep this body here of skill.md to under about 500 lines of text, or we could say that's roughly about five

7:25

thousand tokens and just keep it at that.

7:29

And when it's bigger than that?

7:30

Well, when it's bigger than that, just split it out.

7:33

The skill folder can actually hold a sub-folder called references,

7:38

and this is a directory, and the agent will only open the files in the references when it actually needs them.

7:46

It's part of a pattern called progressive disclosure, which is to

7:50

say disclose additional information like this only when it is needed.

7:54

So staying lean is one thing, but some steps you really don't want the agent guessing out at all.

8:00

So guessing at what?

8:02

Every time the model runs your skill, it reads the instructions and improvises through them.

8:08

For loose steps, that's fine.

8:09

A lot of paths get you to the right answer.

8:12

But for a step that has to be exactly right every single time, you don't want the model regenerating the logic on the fly.

8:19

Hmm, this sounds to me like a...

8:21

Best practice number four?

8:23

It is.

8:24

Make use of deterministic scripts.

## When Agents Shouldn't Guess

8:27

Match how prescriptive you are to how fragile the step is.

8:32

So, loose step, write instructions.

8:34

Fragile step, right code.

8:36

Okay, and code, that code is where?

8:38

The skills folder that holds a scripts directory.

8:43

So scripts directory, same idea as references.

8:50

You drop a script in there, say script one.

8:56

And the skill body just tells the agent, run this.

9:01

The script doesn't get loaded into context, so you'd save tokens as well.

9:05

And it's more reliable than having the model improvise from scratch every time.

9:09

Now you do have to be explicit about intent though right, so the model doesn't just kind of read the script as reference material.

9:16

Yeah, exactly.

9:18

Say, run this script or read this as reference.

9:24

Don't leave that to a guess.

9:26

Yeah, and that works in Claude Code, but it isn't just an Anthropic thing.

9:29

Opening a codex works roughly the same way as well.

9:32

So back to my compliance report, the one where the row totaled and reconciled.

9:37

Yeah, the math one.

9:38

Yeah, that one.

9:39

The masked up is now a deterministic math script.

9:45

The model doesn't add the numbers anymore.

9:47

It calls a script that adds the numbers.

9:50

And that whole class of bug just goes away.

9:54

Yeah, because the script doesn't guess.

9:56

This script, math script here.

9:58

It's running code.

9:59

Right.

9:59

And the answer isn't write more test.

10:02

You can test your way to trust.

10:05

A test only catches what you already thought to check.

10:08

The answer is, for the parts that have to be right, take the guess out of the loop.

10:13

Yeah, right.

10:13

So this is moving away from probabilistic, which is what an

10:18

agent does by itself into being more of a deterministic model instead.

10:24

And I've been doing this a lot in the skills that I build.

10:26

I don't want to make the agent make guesses if something can be hard coded as logic deterministic,

10:33

because if the agent is having to make probabilistic decisions,

10:37

those decisions will not always be consistent across multiple runs.

10:41

So it was skill you built yourself and that you've read and that your hardened the fragile steps on, that's a skill you can trust.

10:50

But not all skills you'll run, you build yourself, right?

10:54

Right? What about the skills you'll run that came from a stranger?

10:59

Which brings us to best practice number five, vet a skill before you run it.

## Can You Trust This Skill?

11:04

So I said a skill can run code.

11:07

The stranger software on

11:09

your machine thing.

11:10

So a skill folder can contain, as we said, executable scripts that we can run, scripts that can access stuff,

11:19

access stuff like, for example, the local file system on your computer, or in fact,

11:26

it could access any API keys that you happen to have lying around.

11:33

Which is exactly what makes skills so powerful.

11:36

But I saw an audit from earlier this year that scanned almost 4,000

11:42

public skills, and over 35% of them had a security flaw of some kind, and 13% had something critical

11:56

going on like a prompt injection or straight up malware.

12:00

Which means we have to treat an agent skill like, well, like any other dependency,

12:04

just the same way we'd check a random package before pulling it into a project,

12:09

which is to say, read what it does and check what it reaches out to.

12:13

So just because an agent's skills are an open standard, that doesn't say anything about whether a given skill is safe.

## Key Takeaways

12:21

Okay, so that's our five best practices.

12:24

A good skill is...

12:26

A skill the agent will actually trigger.

12:30

Built with real hands-on expertise.

12:34

Kept lean so it doesn't fill up the context window.

12:38

With a deterministic script whenever a guess would be dangerous or just inconsistent.

12:45

And vetted before it ever runs.

12:48

And look, this is all moving fast.

12:50

It's an open standard and more agentic platforms are adopting it.

12:54

So this list is going to grow.

12:56

Which is really us asking what did we miss?

13:00

If you've built agent skills and maybe you've got a sick best practice, well drop it in the comments.

13:06

Preferably one that isn't malware.

13:08

Yeah, preferably.