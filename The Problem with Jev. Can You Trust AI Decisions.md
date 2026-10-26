
ref: https://www.youtube.com/watch?v=_yO_Q7qo0HQ&t=1s

0:01

Will it rain tomorrow? It is decidedly so.

0:06

Oh, really? How can you be so sure? Reply hazy. Try again.

0:12

Okay, I'm trying again. How do you know it's going to rain? You seem pretty confident about that.

0:18

Um. Better not tell you now. Okay.

0:21

That's not helping.

0:23

This is clearly not going to give me the answers I need.

0:25

You may have heard about a new approach to AI that's called Jev,

## Understand the Problem with Jev

0:31

and my friend Martin did a really great explainer video here on the channel. So go check that out if you're not familiar with this.

0:38

It's a fascinating new technology, and it's designed to do something very different

0:43

from what an LLM or large language model that we've all become familiar with.

0:48

The big difference is an LLM generates words. Lots of them. Jev makes decisions,

0:55

quick decisions, and that's potentially a big deal for automation,

1:00

but I have a problem and it's a very cybersecurity guy kind of problem.

1:05

And yes, it's with trust.

1:08

Yeah. I mean, who other than cybersecurity people would come up and spend so much time developing a concept we call zero trust.

1:17

Yeah. My tribe is often accused of having trust issues, but that's a whole other story for another video.

1:22

In other words, how do we know that the particular Jev instance that we're talking to isn't just some sophisticated fortune telling ball

1:31

with probabilities attached to it?

1:34

It's essentially a black box and we can't see into it.

1:39

We can't determine how it came up with its answers. So we don't know if they're wrong. And if they were, how would we know?

1:45

Let's explore that question.

## Compare Jev Decisions with LLM Outputs

1:47

Let's start with LLMs. So LLMs give us something to inspect.

1:52

We've got input that goes in. So a prompt.

1:55

Then we've got text that comes out. And with an LLM you get a well worded response.

2:01

Now that response may be wrong. It may be completely bogus.

2:05

It may be even confidently wrong, and we call those hallucinations,

2:09

but at least there's something there that you can inspect.

2:13

So you can ask the question, why did you come up with this?

2:18

You can challenge it. You can even have another LLM that goes in and inspects the results and looks over the model.

2:27

So you could look at all of those kinds of things.

2:30

You could look at the tools that the LLM used. You could look at the data that was used to train the model.

2:37

So all of those things are available to you, including a chain of evidence around that decision.

2:44

So it's not perfect. Far from it, but there's something to observe.

## Separate AI Confidence from Evidence

2:48

Now let's take a look at Jev here. We've got input going in. And then we get a decision that comes out.

2:56

Yes 97% okay. That's incredibly useful for software

3:00

because it's not going to have to go through and interpret all of the stuff that came out.

3:06

It gets a structured decision and gives you a probability of confidence.

3:11

That's one of the things that makes Jev really interesting, this business here about the confidence.

3:18

The probability tells me something about the model's confidence,

3:23

but it doesn't necessarily tell me the reason for the decision.

3:27

And those are two very different things.

3:29

Confidence isn't necessarily evidence and it certainly isn't proof. Here's a simple example.

3:36

Let's say we start with a security alert. So something comes in and tells us we're under attack.

## See How Jev Changes the AI Attack Surface

3:42

And Jev tells us that what you should do is contain that particular host as a response, and it gives us a 97% confidence.

3:52

Okay. That's impressive. Saved us a lot of time. Told us what the problem is and even what we need to do,

3:58

but suppose I'm the security guy responsible for that decision.

4:02

I want to know why did you tell me that? Where did you come up with that? Was it because the process matched some

4:10

known malware? Was it that the IP address was known to be malicious?

4:16

Was there some unusual behavior that we observed? Was the machine especially sensitive,

4:22

and therefore we're going to build more protections around it as a result?

4:27

Or was there some sort of authorization problem that the model recognized and didn't understand?

4:33

Or did somebody manipulate the information that went into the model or even the model itself?

4:40

Because from a security perspective, the input and the model are part of the attack surface.

4:46

Let's imagine we have an attacker who has figured out the information that Jev is going to be looking at,

4:53

and they do something to manipulate that information that's going into the model.

4:59

Maybe they alter a log, maybe they manipulate some metadata, maybe they poison a data source that was used to train the model.

5:08

Or maybe they exploit some weakness in the workflow feeding the model.

5:12

Somewhere along the way, the model could make a perfectly consistent decision based on corrupted information.

5:19

Then what do we have? Well, you know the old saying,

5:23

garbage in, in this case, confident garbage out.

5:27

And here's the scary part. The model still will say 97% confidence.

5:33

That doesn't mean that the decision is trustworthy.

5:37

It means the model is confident that given what it saw, that's what the answer should be.

5:43

But it could be confidently wrong, or the model could just be wrong for an entirely innocent reason, in the same way that LLMs hallucinate.

5:50

But how would you know in any of these cases?

5:53

And this brings me to an important concept in cybersecurity. It's this idea of observability.

## Build Observability Around AI Decisions

6:01

When something goes wrong in a traditional system.

6:04

I want to be able to reconstruct what happened. I want to know what came in. I want to know what changed.

6:11

I want to see what rules fired in the system. I want to know what data was consulted to make the decision.

6:20

What decision was actually made and who caused it or what caused it, and ultimately, why.

6:27

So what I need ultimately from all of this is I need an audit trail.

6:34

I need something that I can investigate and verify that the operation is as we intended.

6:42

That's how we investigate. That's how we detect attacks. That's how we establish accountability.

6:47

If I'm going to take evasive actions that might shut down a system,

6:52

I need to be sure the advice I'm getting is correct and not just confident.

6:58

So where's the visibility we Jev?

## Break AI Decisions Into Verifiable Steps

7:00

It's going to give us structured outputs and answers, and it even gives us probabilities to tell us how confident it is,

7:07

and Jev, specifically designed to be embedded inside structured workflows. That's all good.

7:13

Easy to plug this in to a workflow. In fact, TypeSafe. The company behind Jev says something that I really like.

7:20

They say instead of asking one big question,

7:25

it's actually better to break it up into a number of smaller questions.

7:31

That way, you end up with a better designed set of of observed abilities.

7:36

It built into the system. So here's an example of what I mean.

7:40

Let's take our alert comes in scenario again.

7:43

And maybe the first thing we ask is not just what do we do, but we say was this particular activity authorized or not?

7:50

And if it wasn't then maybe we say, what kind of evidence do you have to support that?

7:56

And then do we have a risk calculation to go along with this and then adding all of those things up,

8:04

maybe we're able to render a decision.

8:06

And that's a lot better engineering, because now you can observe the individual decisions that went into making the final decision,

8:15

instead of just treating the whole thing as one big black box that you can't see into.

8:21

So what we want to do is do improvement through refinement.

8:26

and each one of these is a stepwise refinement of the previous.

## Understand Why AI Predictions Are Hard to Verify

8:30

But there's still a fundamental question as a security guy, this is how I'm wired. It's verify then trust.

8:37

It's not trust then verify. So here's the problem.

8:44

If Jev tells me contain this machine 97% okay, we've got a number,

8:49

but what am I exactly verifying?

8:52

I can't verify that Jev have produced the output.

8:54

I mean, I know it came from Jev, but I don't know where it came from.

8:58

I can verify that the output conforms to the expected type.

9:02

I can record the probabilities, I can log the inputs. I can audit the surrounding workflows, all of that kind of stuff,

9:10

but can I really independently verify the intelligence that produced that decision?

9:15

That's a lot harder to do because I don't have a proof. I have a prediction, and guess what?

9:22

Attackers love things that we can't see. Think about traditional security controls.

9:28

If an attacker compromises it, I get evidence. I get logs, events, changes, anomalies, indicators of compromise,

9:36

all of those kinds of things that I can look at later and decide what actually happened.

9:41

But imagine a compromised AI decision system that simply starts with subtly different decisions.

9:48

Not everything is compromised, just 1% more likely to approve the bad thing than it used to be, or for a particular type of target.

9:58

Maybe it starts getting a little more inaccurate. So the thing is accurate. It's good, it's doing things,

10:05

and then all of a sudden it's not. I've built up confidence from these, so I don't even question the result in this case.

10:14

That's potentially a lot harder to detect, because every individual answer may look perfectly reasonable by itself,

10:21

and our belief in the system has become self-assessed with that confidence.

10:27

We believe it because we've seen it again and again, and our confidence will increase over time,

10:33

and we will become less critical in our analysis of those results.

## Secure Jev with Independent Controls

10:38

So what's the answer? I'm not saying don't use Jev.

10:42

Quite the opposite. I think this kind of capability can be extremely useful to us,

10:46

but I would treat the AI itself as an untrusted component and then put security controls around it.

10:54

We need things like input validation. I need to know what's going into it.

11:00

I need to make sure that I have independent signals that are all coming in and not relying on a single source.

11:06

I need to audit the logs. I need to look for drift in the model's behavior.

11:12

Look for anomalies and have humans involved in the escalation process

11:18

with independent verification for some of the high risk decisions.

11:22

So we keep the human in the loop, and critically, don't let Jev be the only thing that knows what happened.

11:28

As an AI moves from just generating text to taking actions.

## Verify AI Decisions Before You Trust Them

11:33

This question becomes even more important if an LLM writes a bad paragraph.

11:38

Well, that's one thing. If an AI decides to block this account,

11:43

or pay the invoice, or shut down the server or approve this particular transaction,

11:49

now we're talking about an entirely different securit problem, because the question isn't just can AI make the right decision?

11:56

It's can I know when it makes the wrong decision? And even more importantly, can I tell whether somebody caused it

12:04

to make the wrong decision?

12:05

Observability is a big concern with Jev now, not that it's necessarily less accurate than an LLM,

12:12

or that there's any particular problem with probabilistic decisions.

12:16

They're not inherently bad. Actually, I think the structured approach is pretty compelling.

12:21

The concern is this, the more we allow AI to make decisions for us,

12:26

the more important it becomes to

12:28

observe, to audit and to verify those decisions.

12:31

Because confidence isn't proof and a probability is not the same thing as an explanation.

12:38

And just because the decision looks legitimate at first glance doesn't necessarily mean it can be trusted.

12:46

Don't just ask what did AI decide? Ask how do I know what it decided?

12:53

Verify. Then trust. So that way we aren't just left with magical AI decisions.