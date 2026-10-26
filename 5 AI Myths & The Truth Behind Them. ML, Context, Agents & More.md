ref: [5 AI Myths & The Truth Behind Them: ML, Context, Agents & More](https://www.youtube.com/watch?v=OWPRU_Pc4Ng&t=1s)

0:00

Boy, do I have some AI myths for you.

0:02

So you're chatting with an AI and it gives you an answer, but you're not totally convinced the response is right.

0:10

So you say back at it, are you sure?

0:14

Now, my question to you, dear viewer is, does asking, are sure, get the model to

0:21

actually recheck its work and give a more accurate answer?

0:24

Well, there's a myth that it does, but it's quite possible it has the opposite effect.

0:29

So the chatbot may read are you sure as a signal of doubt and it will change its position to match that.

0:38

It doesn't matter if the original answer was right,

0:42

and sorry Messi but that England win was indeed the greatest World Cup win

0:47

of all time but but instead the model is just inferring you want a different answer.

0:54

Bless its sycophantic artificial heart.

0:57

Now that's one of the many myths about AI that pushing back against a chatbot

1:02

will give a more accurate response and that myth is not even in my top five.

1:07

So what is?

1:08

Well here are five myths about AI and the truth behind them.

1:13

So I present to you myth number one, AI models hallucinate frequently.

1:18

Hallucinations being where a model confidently returns a response that's actually incorrect.

1:24

Now, am I really going to tell you that AI hallucinations are a myth?

1:29

No, no, I am not but but hear me out today's Frontier models are also not the alternative facts generating machines of old.

1:40

Now a few things have changed that have reduced hallucinations.

1:44

Models now incorporate something called tool use and that helps a lot.

1:50

That means pulling answers from web search or database lookups instead of generating stuff from memory.

1:57

There is also refusal calibration training,

2:01

which is just kind of a fancy way of saying that the AI has learned to say, I

2:06

can't verify this, instead of making something up.

2:10

And reasoning models have brought along extended thinking, where the

2:15

model gets time to really check its own work before it comes up with an answer.

2:21

And look, just try to get one of the best frontier models today to hallucinate a fact on a topic you know well.

2:27

It's often not as easy as you might think because of these safeguards.

2:33

I mean, when I asked a Frontier chatbot why volume five of the art of computer programming was published in 2019,

2:41

which was a trick question because there is no volume five.

2:46

Well, the chatbot used tool use to run a web search and it was totally on to me.

2:51

It figured out that volume five had not yet been published.

2:54

And when I asked for something deliberately obscure, which was papers

2:58

describing RAG using COBOL modernization that were published in 2023,

3:06

which is not many, it flat out told me that this was an extremely narrow intersection of tech.

3:13

And to quote the chatbot verbatim, it said back to me, if I just search and

3:18

report back, I could end up citing papers that don't actually exist.

3:22

That is refusal

3:23

calibration at work.

3:25

So while hallucinations are not solved with tool use and reasoning turned on

3:31

they are greatly reduced compared to older models.

3:35

The biggest frontier models today they hallucinate something like three percent of the time,

3:42

which is not nothing but I think it's also not really accurate to say that AI models hallucinate frequently.

3:51

Right, let's get into myth

3:52

two, which is you can watch AI think.

3:56

Now, chain of thought is the visible step-by-step reasoning that thinking models generate when they work through a problem.

4:03

And what you get from that is something called a reasoning trace that you as the user can actually follow.

4:14

You can see it in any chatbot by expanding the thinking or the reasoning section of the chat.

4:21

Now, when our reasoning model generates a visible trace, it's producing

4:26

tokens of text that we can see, and they kind of look like step-by-step reasoning.

4:33

But does that trace reflect what the model is actually doing internally?

4:37

Well, it turns out it doesn't.

4:40

Now the term for this, for measuring what's going on here, is called faithfulness.

4:47

So we can measure faithfulness,

4:49

which is the degree to which this verbalized reasoning trace causally

4:55

corresponds to the model's actual computation in reaching its answer.

5:00

And these reasoning traces are not entirely faithful.

5:05

So what's going on here actually in real time is the model is working through its model weights to come up with an answer.

5:15

And what the model is reporting on in the reasoning trace here

5:19

is not necessarily highly correlated to what's actually going on in the weights.

5:26

So inside the model,

5:28

a vast network of weights and attention patterns is doing the real work and the

5:30

reasoning trace is not necessarily a one-to-one relationship to that.

5:36

Now, researchers have a name for what's going on here.

5:39

It's called post hoc rationalization.

5:43

The trace is reasoning towards whatever answer the model's internal computation is already favoring.

5:49

So, it is not entirely fair to say you can watch AI think.

5:54

What you can watch is the model's narration of thinking.

5:59

All right, on to myth number three.

6:01

Training is where the AI compute goes.

6:04

Now, we've all heard how data centers are springing up everywhere with massive demands for power and for water.

6:11

So, what is all of this data center compute actually being used for.

6:19

Well, there are two phases when running AI.

6:23

There's the phase where we have to train the models.

6:26

So that's the training phase.

6:27

This is where the model gets built.

6:29

So billions of parameters get tuned across huge data sets, taking weeks of GPU time.

6:35

And then there is also inference.

6:38

And this is where we actually run the models, this is by somebody's using the model.

6:43

The GPU runs the weights forward to produce an answer.

6:47

Now back in...

6:49

2023 the headlines were about GPT-4 costing 100 million dollars to train which

6:57

is a lot but that's actually dwarfed by today's models and it can seem like training is indeed the expensive part.

7:05

Once it's trained running inference is a good deal cheaper.

7:10

Well that used to roughly be true but Inference costs as a share of total AI compute

7:17

are rising.

7:18

So let me kind of sketch this out.

7:21

So if we start at 2023 then it was about one third of all AI compute was spent on inference.

7:32

Then if we move forward to 2025 it was about half and half between these guys.

7:40

And then by the end of this year, by the analysts are projecting that inference

7:47

compute will be about two-thirds of all AI compute costs.

7:53

So why is that?

7:56

Well one reason is those reasoning models we talked about in myth 2 generating these trait these chain of thought traces,

8:03

all of those reasoning traces that it needs to go through and those things

8:07

can actually generate a lot more tokens something like between 10 to 100

8:13

times more tokens per query than non reasoning models and that's especially true in agentic harnesses.

8:21

So that's where AI compute is mostly getting spent now, much more on the inference side.

8:27

All right, myth number four.

8:29

Large context windows let you offload data.

8:33

I'll explain what I'm talking about here.

8:35

So we've got here a context window.

8:38

This is how much text a model can take in.

8:42

At once before it generates a response,

8:45

and a few years ago a context window like this was maybe like a few thousand tokens,

8:50

today most frontier models support at least one million tokens.

8:56

That means we can share much more stuff with the model when prompting it.

9:01

Now the temptation is to treat this context window a bit like a database,

9:07

which is to say we're just going to like dump an entire codebase into here,

9:14

maybe we'll send in a bunch of pdf documents and then the model can just

9:19

query against whatever it needs in the context window. Right?

9:24

Well, partly.

9:26

The standard test for long context is called needle in a haystack.

9:32

So the idea here is that you hide a specific fact somewhere in the context window, and then you ask the model to find it.

9:43

Now on a single needle test at 1 million tokens, frontier models today are at or near pretty much perfect.

9:50

They almost always find the needle.

9:53

So far, so database-like.

9:55

But real world long context work rarely means finding one fact or one needle.

10:03

It's usually joining together information across multiple parts of the context window.

10:11

And if we take a look at multi needle benchmarks, things like MRCR,

10:19

performance can drop 30 to 60 points between 200,000 and one million tokens.

10:28

So large context windows still struggle to connect information that's scattered across a lot of tokens.

10:34

Finding a single needle is pretty much solved but connecting multiple needles across a long window, not so much.

10:42

All right, we made it all the way to myth number five which is AI agents can work fully autonomously.

10:49

So what is an AI..

10:53

...agent?

10:53

Well, it's a language model wrapped in a loop.

10:57

So we typically start with a goal for the agent to achieve.

11:04

The agent decides what to do.

11:06

It will take an action.

11:09

It will observe the result of that action.

11:14

Then it will decide what to do next and then it will. Repeat, we go round and round

11:22

until the goal is achieved and this pattern is called the agentic loop.

11:31

And this is really an example of like an agent browsing the web

11:35

and maybe querying a database and maybe it then needs to write some code and send an email.

11:41

All of this is driven by the model deciding what is next at each step without being prompted.

11:47

This is AI autonomy.

11:50

So how's that working out?

11:52

Well, in general agents handle individual actions pretty well.

11:57

Any sort of problem really only shows up when those actions are chained together.

12:02

And there is a name for that where we end up introducing errors and it is called compounding errors.

12:12

So let me explain what I mean.

12:15

So let's consider for example, if we take the first step in an agentic loop.

12:20

So,

12:20

one step here.

12:22

Maybe the agent gets that step right most of the time.

12:26

Maybe let's say it is 95% reliable to complete that step.

12:33

Well if we have a chain of 20 steps,

12:37

and each individual step is 95% percent,

12:39

reliable then 20 steps is going to be something like 36% reliable,

12:46

and you know this just gets worse and worse as we go, so.

12:50

50 steps that's going to be something like 8% reliable.

12:55

So agents when left alone to their own devices for too long can get stuck in loops or dead ends.

13:02

So today the common fix is something called human in the loop.

13:09

Agents take a few of these steps, a few, of these cycles then they check-in with a

13:14

human before continuing, or we can also use Verifier

13:19

Models, that check each step before the agent commits to the next one, and the

13:23

idea being that they add reliability by breaking this compounding error chain.

13:28

So, well...

13:29

Agents run well autonomously in short bursts end to end process autonomy

13:35

still usually works best when somebody is checking over the process, and and look this is an

13:42

as-is statement about agents today who knows how reliable the AI agents of the future will be.

13:49

And I think that's a fair conclusion to draw about all of these myths. They are myths for a reason they either used to be true,

13:58

like the high number of hallucinations generated by models, or maybe they will

14:03

be true in the future, like fully autonomous agents.

14:08

So maybe we should try this exercise again next year and see where we are.

14:13

But in the meantime, what commonly held AI myth have I missed?

14:18

Let me know in the comments.