ref: [LLM & AI Agent Benchmarks vs Reality: Why AI Applications Break](https://www.youtube.com/watch?v=nVImVgKpoOY)

0:00

So your large language model, it scored really high on a leaderboard, right?

0:05

Number one, LLM for some particular task, right.

0:08

And that's great.

0:09

But the thing is, when you're actually using that LLM in your AI application or your agent,

0:15

maybe users are waiting a really long time to get back their answers.

0:19

And the thing, is maybe it's correct, or maybe half those answers are wrong.

0:23

So what happened here?

0:25

Well, the leaderboard here tested one thing, but your production environment tested.

0:30

Everything else and that gap between a benchmark score and the real world performance is exactly

0:36

what we're going to be breaking down in today's video.

0:39

So whether you're building an application like a chat bot that's answering customer service requests

0:45

or RAG which is answering questions from PDFs and your other types of data by adding it to your prompt,

0:51

or maybe code assistants helping you write code or just building agents that can interact with your services.

0:57

The thing is, no matter what you're building, you're always going to be balancing for three different things.

1:02

And I can kind of visualize this in a triangle here, where at the top you've got accuracy.

1:07

So how accurate is the model?

1:09

Is it giving you those right responses?

1:10

And then secondly, what's the performance of this model, right?

1:13

How long are users waiting to get back response?

1:16

And then sometimes a toughy conversation is, hey, how much is this costing us?

1:21

And the thing is you can typically optimize for two of these different qualities

1:26

in your agent or application.

1:28

But the third one is going to end up suffering a little bit.

1:31

So let's say we have a huge accurate model, and we want to run it at a super performative rate,

1:38

right? To be able to handle hundreds or thousands of users.

1:42

Well, that's going to ended up costing us a little.

1:44

But we might have a cheap model over here that is super performant.

1:49

And the thing is, while it might give us quick answers, they might not be as accurate.

1:53

And so.

1:54

Benchmarks and evaluations are how you figure out where your system is actually going to land on this triangle here.

2:01

And you want to figure that out before your users do it for you.

2:04

Now, there are two main types of benchmarks that we're going to be taking a look at.

2:08

And the first is model evaluation.

2:12

So how smart is this model?

2:13

Can it reason?

2:14

Is it accurate?

2:16

And, you know, is it able to answer the questions for our specific domain?

2:20

And then secondly, we have to take a look at system evaluation.

2:25

So how fast is this?

2:27

Is it able to handle the number of users that we want to be able to scale?

2:31

And what does the cost per request look like?

2:33

And so you need to have an understanding of both of these two types.

2:37

But first, we're going to start with model evaluations.

2:41

At the most basic level, model evaluation is when you give the model some type of question.

2:46

And you grade the LLM's response to be able to determine if that's correct or incorrect.

2:52

And one of the most well-known benchmarks is the MMLU

2:56

or the Massive Multi-Task Language Understanding, or in some cases nowadays, the multimodal MMMU.

3:05

Now, you can think of it as a standardized test where you're grading the model's responses in various types of domains,

3:11

like say for example, organic chemistry, or say for example, world history.

3:17

And the answers that the model gives are then compared to known correct ones.

3:22

And we're able to use this as a reference based benchmark because we know what the answers will be.

3:28

But for other domains, for example coding, we're able to use other types of

3:32

domain based benchmarks like the SW bench or the terminal bench.

3:37

And as the name implies, these make the model perform like a software engineer that's doing coding or using the terminal.

3:44

And for some cases, we can imagine the situation where the model is

3:47

assigned some type of bug ticket from maybe a Git repository.

3:52

And we're then using the model to explore the code base, see if it can

3:57

find the correct files to be able to implement some type of code fix or modify the code.

4:03

And then run test in order to see if that answer is solved or didn't solve the problem that initially occurred.

4:11

And this is what's known

4:13

as an execution-based benchmark.

4:16

But a lot of real-world use cases don't have one right answer or a test SWE that we can run against.

4:22

Because if someone asks a customer service question, there

4:24

could be a hundred valid ways to respond correctly to that question.

4:29

So you also need a reference-free evaluation.

4:32

Being able to judge things like, is the tone appropriate?

4:34

Is it actually helpful?

4:36

And did the model hallucinate any details about our company or our products?

4:40

And that's where something known as LLM as a judge comes in, where

4:44

you use a powerful model to critique the outputs of the system you're testing.

4:48

And by critique, we really mean this.

4:50

So let's say this is our LLM or our AI application here, where we have the user's input right here and the model's response.

4:59

And what we do is we combine those two outputs together, so the input plus that response.

5:07

And send that to this evaluating model, so the LLM as a judge.

5:12

And this one uses a rubric that it's been trained on to be able to validate if the answer has been hallucinated

5:20

or if it's correct and answers the user's original question.

5:25

And the one catch here is that you can't blindly trust the LLM here in this situation to make that call.

5:31

Here's where you need humans in the loop in order to evaluate if those.

5:36

Scores match what a domain expert would say.

5:39

And so we use experts in the field to be able to label data,

5:43

and then that LLM can scale up what those good responses and bad responses look like,

5:49

so that we're able to evaluate hundreds or thousands of different

5:53

outputs from a model by being able to do this using an LLM.

5:57

So these are just several examples of evaluations that we see in the field right now.

6:02

This in addition to agentic evaluations or language evaluations for things other than English,

6:08

are commonly used to determine, hey, is the model performing well?

6:13

And is the the model right for this type of domain?

6:15

Now, let's talk about the other half, which is system evaluation and being

6:20

able to understand the performance of our AI application or agent.

6:23

Because your model could ace every accuracy benchmark, but if it can't handle real traffic, then none of this matters.

6:30

Now, when we benchmark inference performance,

6:33

where Inference is the process where you give input to the model and the

6:38

LLM generates an output like Red Hat is a software company, blah, blah blah.

6:45

Well, there are a few key metrics.

6:47

First off is the time to first token.

6:49

So how long does it take for us to get our first response back from the model?

6:56

How long is the user waiting to see that first word?

6:59

Now there's also metrics that we wanna take a look at such as inner

7:03

token latency.

7:05

So how fast do the rest of the tokens stream in after the first one?

7:09

And there's also request latency.

7:12

So how long does it take in total to get that response back and being able to measure throughput?

7:17

So how many of these requests can we handle one at once?

7:21

Could it be five?

7:22

Could be 1000?

7:24

That's what throughput is known as.

7:26

Now, why do these matter?

7:28

And why do we measure them separately?

7:30

Well, that's because inference happens in two distinct phases.

7:34

So the first one is called pre-fill, where the model processes your entire prompt at once.

7:40

That is what's compute heavy.

7:42

Then there's the stage of decode, where the module is generating tokens one by one.

7:49

And that's what's memory heavy.

7:52

And the reason why this is important is that these phases have completely different bottlenecks,

7:56

which means that the shape of your workload changes everything.

8:01

So let's think about typical workloads.

8:03

So I'll give you a couple examples of applications that you're trying perhaps to build or using today.

8:09

So let say for example, a chat application, right?

8:12

Customer service, chat bot responses.

8:15

You might have inputs of say for examples 128 tokens and maybe 1098 output tokens.

8:23

And let's say for a RAG example, working with our data, well, we're pulling in huge parts of chunks of documents.

8:30

And for this situation, maybe it's 4,000 tokens and an output of 512 output tokens.

8:38

And then finally, a lot of us are using AI coding assistants and agents.

8:42

So agents might be calling tools, getting back 512 tokens and now putting 512 tokens as well.

8:50

The thing is, if you're benchmarking with the wrong token distribution,

8:53

you're going to see radically different results when it comes to the performance of your AI application.

9:00

And so that's why it's important to set up service level objectives or SLOs.

9:06

And what these allow you to do is measure and define targets.

9:10

Say for example, for a chat application, we want 99% of requests, which is known as the 99th percentile here.

9:19

To be under, say for example, 300 milliseconds.

9:24

And so by understanding what type of request I'm going to have to my AI

9:28

application and the output I'll get back, I'm able to benchmark against that.

9:33

Tools in the open source ecosystem allow you to simulate realistic types of traffic patterns.

9:38

So for example let's say we have thousands of documents that need to be summarized.

9:42

Well, this is really predictable.

9:43

This is what's known as offline inference.

9:45

But in situations like code assistance and agents, we do something different, which is known as online inference.

9:52

So requests might come in one at a time, but in many situations, they'll be concurrent or at different intervals.

9:59

And being able to understand what types of traffic patterns you may see in your application

10:04

and the different workload types allow you to optimize for these different metrics and benchmark this for your end user,

10:10

which is really important when you scale up your application.

10:13

So what you're looking for is the inflection point.

10:16

And let me visualize this for you in a chart like this with the time to first token here.

10:20

And remember, as this rises, users will get a little bit iffy and the requests coming into the system.

10:27

And at low traffic, the latency, it stays pretty flat, right?

10:30

But as you push more and more requests through, eventually you're going to hit this inflection point and this is going to spike.

10:38

And so the sweet spot, which has maximum throughput while staying inside of our latency targets right around here.

10:45

Is going to be the number that we can use for capacity planning.

10:49

Now, everything we've talked about so far applies to a single model doing a single task,

10:53

but agents are a little bit different because an agent isn't just one model call, it's a chain of decisions, right?

11:00

Starting from the user's input or request going to our agent, right,

11:05

over to some type of orchestrator, right in order to be able to decide if

11:10

we need maybe some type of routing to a tool call here.

11:15

Or maybe routing to get information retrieved from a database,

11:20

or maybe do some type of code execution and pull those inputs together

11:26

and reason on that in order to make a safe and informed decision.

11:31

But the thing is we can't just evaluate this final output, right?

11:34

Because all of these steps previously need to be checked, right.

11:38

Did we understand, say for example, the user's intent correctly, right,?

11:44

Or did we pick the right tool when we decided to call this MCP server?

11:47

Or did that retrieval through our vector database actually return the right relevant context in order to generate this response?

11:55

And each link in this chain of decisions in an agent is a potential failure point.

12:01

So each one needs its own evaluation.

12:03

You can think of it as a pyramid, right?

12:06

So in this pyramid in order to evaluate our agents, we've got the base system, right?

12:12

This is what we just talked about, system performance.

12:14

Is our system fast enough?

12:17

Can it scale?

12:18

Are we able to handle multiple users?

12:20

Next is formatting.

12:22

Are we formatting our responses correctly in the way that our application and end user expects?

12:28

Because a system that's not giving that correctly isn't useful at all.

12:32

And then is next, safety and bias.

12:35

Say for example, our final output.

12:36

Did it contain any private user information?

12:39

Was there any identifying information that we could get in trouble for?

12:43

So being able to check this with safeguards and guardrails is really important.

12:47

Whatever that means for your specific use case.

12:49

Next up is factual accuracy.

12:51

So being to cut down on hallucinations by say, for example, using tool calls, grounding in real world data.

12:58

And then finally are these domain specific evaluations.

13:02

And the mistake that a lot of teams make is actually just starting from the top of the pyramid.

13:06

But if your system can't handle the load,

13:08

if you don't have these evaluations throughout the entire agentic process, well, then everything's gonna collapse on itself.

13:15

So to bring it all together, benchmarking AI systems isn't just one thing.

13:20

It's model evaluation and system evaluation working together.

13:24

So on the model side, you've got standardized benchmarks that can tell you accuracy in different types of domains, right?

13:30

So maybe just general understanding.

13:32

Or say, for example, applied AI encoding or agentic use.

13:37

And don't forget, we also have the LLM as a judge that with the help of a human evaluator and annotator,

13:43

we can scale up the responses and evaluations to different types of open-ended responses.

13:50

Now, on the other side with the system evaluation, we're looking at

13:54

things such as the latency, so how long a user is waiting to get their response back.

13:59

But also the throughput.

14:01

So how many users can we serve at one time?

14:04

And what's the cost going to look like when we do this at scale, whether we're using an API or we're running our own models.

14:10

And when we talk about agents, we bring all of this in and layer it into every step of the agentic flow.

14:17

So from the user's input here to when we're orchestrating and calling tools

14:22

to being able to perform safety checks before giving the final response.

14:26

Well, we can pull in all of these fundamentals in order to evaluate each step of the process, and the loop continues.

14:33

But the key takeaway here is that a leaderboard score for a model's performance in a certain area is just a starting point.

14:40

It's not the finish line, because real benchmarking happens when you test with your data,

14:44

with your realistic traffic patterns, and your own definition of success.