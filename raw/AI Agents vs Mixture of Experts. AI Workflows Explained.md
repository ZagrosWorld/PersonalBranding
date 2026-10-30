ref: [AI Agents vs Mixture of Experts: AI Workflows Explained](https://www.youtube.com/watch?v=4-FH09AMsp0)

0:00

If you're familiar with AI multi-agent workflows,

0:04

you might have seen some form of this architecture before.

0:08

So at the top here, we provide

0:12

some input to an agentic workflow.

0:15

And that will ultimately kind of flow down here

0:18

to produce some output in the end.

0:22

Now if we look into the boxes,

0:24

typically you would have at the top here,

0:27

a planner agent that's responsible for distributing

0:32

work to the agents within this workflow.

0:35

And then, each of these agents.

0:38

So, let's say, we've got an agent here.

0:40

We'll just call this agent A

0:42

and agent B and C.

0:45

Each one of these guys

0:48

does specialized work, is specialist in a particular task.

0:53

And then once it's done its work,

0:55

then the results flow down here to the aggregator.

1:00

And that aggregator agent prepares a response.

1:03

And that's how we get our output.

1:04

So that is an agentic AI workflow.

1:07

But in AI, there's another architecture

1:10

that we've had for quite a while that's gaining popularity.

1:14

And that is called mixture of experts.

1:18

And at a high level,

1:20

it has a very similar-looking workflow.

1:24

So instead of a planner, we start with a router

1:27

which receives the input and that dispatches the work.

1:30

And then we have here a series of experts.

1:35

Let's call this expert A, expert B and expert C.

1:41

And these guys, they work in parallel.

1:45

And then at the bottom here, we have a merge component

1:50

to reassemble the process tokens into a single stream.

1:53

So it kind of begs the question:

1:57

what's the difference between these two things AI agents and mixture of experts?

2:02

And the answer is, well,

2:05

quite a lot of difference actually.

2:07

But something they both have in common is

2:09

they are very much part of frontier AI models today.

2:12

So let's discuss what they do

2:14

and how they can be used together.

2:17

So AI multi-agent workflow is they perceive their environment,

2:21

they make decisions, and they execute actions towards achieving a goal.

2:24

And all of this happens with minimal human intervention.

2:28

The agents, they typically use LLMs that have been given

2:31

specific roles and tools and contexts.

2:33

Now agentic AI workflows, they're

2:35

usually composed of modular components,

2:38

like, for example, one module

2:40

that might be the perception module.

2:43

That's kind of how the agent senses or ingests

2:46

information from its environment or its user input.

2:49

Then there's also a component

2:51

typically for memory.

2:53

This is the knowledge store.

2:56

That memory can be working memory for remembering the current context. Or,

2:59

it could be long-term memory for knowledge accumulation

3:02

over time, like domain facts or remembering user preferences.

3:06

And then there's an assortment of specialized agents.

3:10

And these are agents that excel at specific domains. So,

3:14

for example, we might have one specialized agent

3:17

that is a data agent that knows how to query databases and clean data.

3:22

We might also have a specialized agent called an analysis agent

3:26

that's trained on business intelligence.

3:29

And then maybe we also have a visualization agent as well

3:34

that creates charts and graphs.

3:37

Now architecturally, these components,

3:40

they form a loop.

3:42

So there's really different stages to this.

3:44

So first of all, they perceive,

3:47

then they're going to consult some form of memory. Remember,

3:51

the memory component.

3:53

From there, they're going to reason,

3:57

and they're going to act based upon that reason.

4:01

And then finally, they're going to observe what happens

4:04

based on that action.

4:06

And then kind of round and round

4:08

we go in this loop.

4:10

And the key here is that each of these agents

4:14

operates at the application level.

4:16

They're making decisions, they're using tools,

4:18

and they can communicate with each other.

4:21

The mixture of experts, on the other hand,

4:23

that operates at the architecture level, and MoE

4:26

is a neural network design

4:28

that splits a model into multiple experts.

4:33

let me draw three experts here,

4:37

although in reality there'll be a lot more.

4:39

And each of these experts specializes

4:43

in a part of the input space.

4:45

And then there's also a gating network at the top

4:49

that routes the input

4:52

to the different experts in this mixture of experts architecture.

4:56

And it goes through this before it gets to the next layer

5:00

coming into the merge component here.

5:03

And that receives all of the responses

5:05

from the experts that were invoked

5:07

and then performs mathematical operations to basically combine the the output tensors

5:12

from these different experts into a single representation

5:15

that continues through the rest of the model.

5:17

And one of the big advantages of MoE

5:21

is sparsity, because only the active expert parameters

5:26

contribute to that input's computation.

5:29

So if we take an LLM example,

5:32

let's say the IBM Granite 4.0 Tiny Preview model. Well,

5:37

that uses 64 different experts

5:42

in its architecture,

5:45

and it has around 7 billion

5:49

total parameters in the model.

5:53

But of those, only about 1 billion

5:58

are active at inference time.

6:01

So that makes it a pretty memory-efficient language model

6:06

capable of running on a single, pretty modest GPU.

6:10

So in an MoE model,

6:13

these experts, they're not separate AI agents.

6:16

They're specialized neural network components

6:20

within the same model.

6:22

So let's consider a use case where a multi-agent workflow

6:26

and a mixture of experts models show up in the same system.

6:29

So let's just imagine an enterprise incident response workflow.

6:34

So we've got a security analyst who's going to start this off.

6:38

And they're going to start off as input by providing

6:41

just an alert bundle into our model and

6:45

maybe a short natural language question, like

6:48

is this lateral movement?

6:50

And if it is, what should I do about it?

6:53

Now that goes into our agentic workflow, and we have a number of components there.

6:58

So we have, for example, a planner

7:01

agent that's going to be the first component that breaks up the request.

7:05

And then it kind of spins up the agentic workflow

7:08

and then passes it along to these specialized agents.

7:11

So we might have a log triage

7:15

agent here that parses the raw telemetry,

7:18

and we might have a threat intel agent here

7:23

that processes indicators and so forth and so forth...

7:27

... as we go down this workflow.

7:30

And this log triage agent

7:32

that could actually be implemented as an LLM that uses

7:37

mixture of experts as its architecture.

7:41

So as the tokens stream in

7:45

to the mixture of experts gating network

7:48

or the router, if you like, that looks at each micro

7:52

batch of text and on the fly decides

7:55

which handful of experts inside the model should handle it.

7:59

Now, only those experts, perhaps,

8:01

we'll go through to expert

8:04

one and maybe expert two,

8:07

but none of the other experts.

8:09

We'll just kind of leave those alone.

8:11

So perhaps it would just use two experts

8:13

out of a total of 64,

8:16

and it would just activate those for that particular micro batch.

8:20

So the forward pass, it's just going to touch a fraction

8:23

of the overall parameters. And the selected experts,

8:26

they process their slice of the representation in parallel,

8:30

and then they come back down

8:32

to the merge function

8:34

down here that mathematically stitches

8:37

that outputs back together before the next transformation layer.

8:40

So perhaps this log triage agent

8:42

is 7 billion parameters as an LLM,

8:46

but only about 1 billion active

8:47

parameters are used during inference.

8:50

So agents,

8:51

they route tasks across the workflow.

8:54

They decide the next step, maybe call at all,

8:57

update shared memory and stuff like that.

8:59

A mixture of experts routes tokens inside

9:02

a single model, deciding which internal parameter slices

9:06

light up the next few milliseconds of compute. And stack them well,

9:11

and you get workflows that reason broadly

9:13

and specialize deeply.