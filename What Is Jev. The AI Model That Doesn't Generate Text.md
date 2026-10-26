
ref: https://www.youtube.com/watch?v=YGgNBcIgI4s&t=1s

0:00

All right, I want to talk about Jev.

0:04

Jev's a new AI model from a startup called TypeSafe.

0:08

And it's a bit unusual

0:09

because it's an AI model that doesn't actually write any text.

0:14

It actually answers questions by picking from a list

0:17

and then giving a probability for each one of those answers.

0:21

Now type safe causes a new type of AI model.

0:24

It's a system one model,

0:27

which is a name borrowed from Daniel Kahneman

0:31

in his book, one of my Favorites, Thinking Fast and Slow.

0:35

Kahneman describes two modes of thinking, human thinking, that is,

0:40

and the first of those modes is called

0:44

system one thinking.

0:46

And system one thinking is fast and automatic.

0:50

So what's two times two?

0:53

You instantly know the answer is four without having

0:58

to really work it out in your head.

1:00

That system one thinking.

1:01

The other type of thinking

1:04

is classified as system two thinking.

1:07

And that's slow and deliberate.

1:10

So if I ask you what's 17 times 24?

1:16

Well, you're probably going

1:17

to need to work through that one step by step to figure it out.

1:21

Or just look at the answer on your teleprompter, which is 408.

1:27

There we go.

1:28

Got it.

## Compare Jev with LLMs and Reasoning Models

1:29

Now, most of the AI models we use are built to write stuff,

1:34

and a chatbot produces its answers one token

1:39

at a time in a forward pass.

1:43

Now a reasoning model goes a bit further than that,

1:46

and it actually writes out its chain of thought as we're going through this.

1:50

So you can actually kind of see what it was thinking,

1:54

which is basically as close to a system two model as AI gets.

1:59

But, but, a lot of decisions inside software

2:03

are not really system to they're just kind of quick judgment calls.

2:06

So let me give you an example of that.

## See What Jev Is Built to Decide

2:09

Let's say that we have got a email

2:13

from customer support.

2:16

And that email says that I was charged twice this month.

2:21

Please fix it.

2:22

Alright.

2:23

So how do we respond to this email?

2:25

Well, the software that's handling this email probably has to

2:30

look at three types of question.

2:35

One of the questions is is this

2:39

a refund request yes or no?

2:43

Another question might be which team

2:46

needs to process this email, maybe the billing team.

2:50

Or maybe it's the technical support team, or maybe it's the sales team.

2:53

And then also how urgent is this request?

2:56

How quickly do we need to respond?

3:00

Now a person just skimming an email like that,

3:04

they would instantly know that refund.

3:08

Yeah, it's yes, this is a refund request.

3:10

That's kind of a system. One bit of work.

3:13

And it's that kind of work that Jev is built for.

3:17

So a common way to automate a support email problem like this today,

3:21

using an LLM would be to send this email

3:25

to the limb and ask for the answers back.

3:29

The answers to these things in a structured formats.

3:32

Maybe we would go through this large language model outputs and tokens.

3:37

And these tokens would represent a format maybe in JSON.

3:42

Now that mostly works, but it doesn't come back

3:45

with a reliable sense of how sure the model is.

3:48

How confident is a large language model

3:51

that it got the answer to these questions right?

3:54

Well, we could ask the model, but whatever it responds

3:57

with wouldn't necessarily actually match the real probabilities.

4:00

The model used to come up with its answer.

4:03

But Jev well, give does come up with probabilities.

## Understand How Jev Returns Probabilities

4:07

So if we send these questions to Jev, we're going to get

4:11

a very different looking response.

4:14

So it takes in two things.

4:17

It takes in what's called state

4:21

which is the data the decision is about.

4:25

So that might include our support email.

4:28

That might include some recent customer charges as well.

4:31

All of that is input into the Jev model.

4:34

And it also takes in each of these questions

4:40

as well into the model as input.

4:43

And are three questions are actually three different types of questions.

4:48

So refund that is a a yes or no question.

4:53

Which type save calls a null a team.

4:57

This team question that really comes down to a choice as to which team is this.

5:02

So picking one option from a list.

5:05

And then that really comes down to a score

5:10

on a scale from low to critical.

5:13

Now all three of these questions go in in a single request.

5:18

And whereas an would write it Json answer out one token at a time,

5:24

Jev doesn't generate any text.

5:27

So all three answers, they all come back at once.

5:31

And that's a big part of why this is so much faster and cheaper

5:35

than an LLM on these types of questions.

5:39

Now we provide questions as input.

5:41

What is coming back?

5:42

I said Jev doesn't give you text.

5:44

What it gives you coming back are probabilities as the output.

5:51

So for refund it's going to be a single number.

5:55

Let's say it's going to come back with 0.9,

5:59

meaning there is a 90% chance that yes, this is a refund request.

6:04

For the team, it's a probability for each one of the options that were part of this choice.

6:11

So for example, the billing choice which is one of the three.

6:15

May come back with a probability score of 0.85.

6:20

And by the way, the answer to choice can only be the options that we give it.

6:25

So if a team is always going to be billing or technical or sales

6:29

and then urgency, well that's going to come back.

6:32

If we kind of put this on a scale pretty high to critical here.

6:37

So this is quite important.

6:39

Now the model can still pick the wrong options

6:44

or score any of these questions incorrectly of course,

6:47

but the probability tells us how likely that is.

6:51

So how do you train a model

## Learn How AI Models Calibrate Confidence

6:55

to give accurate probabilities like this?

6:58

Well, let me go back to training traditional LLMs for a moment.

7:03

Most language models they start with a stage known as pre-training.

7:08

So you pre-train a model first.

7:12

That means the model reads

7:13

a huge amount of text and it learns to predict the next token.

7:17

Now that creates a model that knows a lot of stuff,

7:21

but it isn't much used to talk to yet.

7:23

So if we want to use this as a chatbot, then we need to go to

7:27

a second stage,

7:29

which is called post-training.

7:33

Now, a lot of post-training

7:35

uses a technique called

7:38

reinforcement learning.

7:41

The model produces an answer.

7:44

Something scores that answer, and the model kind of gets nudged

7:48

towards the answers that score well.

7:50

So the question is what's doing the scoring?

7:53

Well, one way to do that is with a technique called RLHF

8:01

reinforcement learning from human feedback.

8:04

So people are doing the scoring.

8:06

Their human raters

8:07

look at two responses from the model and they pick the one they like best.

8:11

And those choices train a reward model.

8:14

And then that chatbot is going to be trained to give answers

8:17

that the reward model scores highly.

8:21

People tend to like answers that sound confident.

8:24

So an unfortunate side effect of RLHF is that a model can learn

8:27

to sound like really sure of itself, even when it's wrong.

8:31

But that's just one form of reinforcement learning.

8:34

Another form is RLVR.

8:38

That's reinforcement learning with verifiable rewards.

8:43

And the scoring here is automatic.

8:47

Did the model get the right answer to the math problem.

8:51

Does the code it wrote pass its unit tests those sort of things.

8:55

And that's a big reason

8:57

that reasoning models today have got so good at math and coding.

9:01

But the reward here only checks whether the final answer was right.

9:06

It doesn't reward the model for knowing how sure it should be.

9:10

And those models spend a while working through their chain of thought

9:13

before they come up with an answer,

9:14

and that can make them a little bit slow and expensive to run.

## Train Jev with Calibrated Decisions

9:18

Now Jev is trained with a different form of reinforcement learning.

9:23

It's called RLCD,

9:27

reinforcement learning for calibrated decisions.

9:31

Now type safe haven't published

9:33

much about Jev's architecture, so I stick to what they have said.

9:37

Well, we know that Jev gives a probability for each option,

9:42

and it's rewarded when those probabilities turn out to be right.

9:46

So that's what the C is all about.

9:49

It's saying that the model is calibrated.

9:53

And a model that's calibrated

9:56

kind of basically looks like this.

9:59

So along the bottom axis here if we map probability

10:05

and then along the side axis here

10:07

we can map whether the model is correct.

10:12

So a well calibrated model

10:15

is going to have kind of a diagonal line much like this.

10:20

So when we say that there is a

10:23

80% probability

10:27

that 80% probability is going to be correct

10:31

about 80% of the time, that's calibration.

## Turn Jev Probabilities Into Software Decisions

10:36

So back to the the refund question.

10:40

That was the first of the three questions we posed to Jev about that support email.

10:45

So if we have probabilities

10:48

we can use them to inform code

10:52

using a threshold like this.

10:57

So we've got a probability threshold here.

11:00

One is certainty zero is definitely not kind of thing.

11:05

So if a probability score is above

11:08

let's say point nine.

11:11

So maybe our score comes back here somewhere.

11:14

That means we can treat this support email

11:17

as a legit refund request.

11:21

And we can send that straight

11:24

to the refund queue for processing.

11:29

If, however, the score comes back anywhere kind of around

11:33

between here and let's say point one,

11:38

well, there's some uncertainty here.

11:41

So the code that received a number like this would know

11:45

to actually get a human involved.

11:48

So now we need to bring in a person to actually check that

11:51

because we're not sure.

11:53

And if a score comes in below 0.1.

11:57

Well I think we can say that's not a refund request.

12:02

So keep calm and carry on.

12:04

We don't need to do anything with that one because the numbers are calibrated.

12:09

The threshold also tells us roughly

12:13

how often the automatic path will be wrong.

12:16

So the more a mistake is going to cost, the higher

12:20

we would set the threshold.

12:23

Now this works for more than support emails.

## Use Jev for AI Guardrails

12:26

Of course, Jev can act as a guardrail that can be used around

12:31

all sorts of things, like around a chatbot that's checking messages,

12:37

going in and out for things like, well, jailbreak attempts.

12:41

But there are limits.

12:42

Jev only takes text in as of today.

12:45

It's not very good at math

12:47

or even counting, so you're going to want to leave that stuff to something else.

12:51

And like any AI model, it can be tricked by instructions

12:54

hidden in the data is reading.

## Combine Jev with LLM Workflows

12:56

So is it time to throw away large language models

13:00

and replace them completely with system one models?

13:03

No, hardly.

13:05

But the two can work together.

13:08

So if you think about a workflow, maybe we have

13:11

Jev in the workflow that can make quick calls like sorting

13:16

that customer support email to see whether it's a refund or not.

13:19

And then in the workflow, we could go to a large language

13:25

model to do the slower work, like replying to the customer.

13:30

And then we could go back to use give to classify

13:35

any response that came back from the customer, which is pretty much

13:39

how Daniel Kahneman said, we work to most of what we do runs on those fast

13:45

automatic system one processes.

13:48

So that's these two stages here,

13:52

and then the slow and careful system two, which is the large language model

13:57

in this case that only kicks in when something needs real thought.

14:02

Oh well, I wanted to to share a thing about the name of Jev as well.

## Explore Where System 1 AI Could Go Next

14:09

Jev is named after William Stanley Jevons,

14:13

who was an economist who pointed out in 1865

14:17

that as steam engines got more efficient,

14:19

Britain actually used more coal.

14:22

That's known as Jevon's paradox.

14:24

So perhaps the same thing will happen with system one models.

14:28

When a judgment call is super fast and super cheap.

14:31

Like with Jev, well, it can go into places where an LLM would be

14:35

too slow or too expensive today, like in every

14:39

row of a database or an every line of a log file.

14:42

Who knows?

14:43

All right, that's Jev.

14:45

Where would a system one model fit into the software that you work on?

14:49

Let me know in the comments.