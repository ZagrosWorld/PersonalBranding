!!! Deep Agents is missing !!!

ref: [LangChain vs LangGraph: A Tale of Two Frameworks](https://www.youtube.com/watch?v=qAF1NjEVHhY)

0:00

LangChain and LangGraph are both open source frameworks designed to help developers build applications with large language models.

0:09

So what are the differences and why use one over the other?

0:13

Well, I think a good place to start. Is to define what these two things are, and let's begin with LangChain.

## LangChain

0:20

Now, we've done a dedicated video on LangChain, and my guess is there's probably a pop up somewhere over my head right now

0:27

encouraging you to watch that video.

0:28

But don't click, not yet. Give me a moment to summarize LangChain.

0:33

Then at the end of this video, if you want any more, you can go back and check that one out.

0:38

Okay. Now, at its core, LangChain is a way for building LLM powered applications by executing a sequence of functions in a chain.

0:48

So let's say we're building an application and the first thing it needs to do is it needs to retrieve some data from a website.

1:00

Once we've done that, we move on to stage two,

1:03

And stage two is to summarize that data that we retrieved.

1:11

And then finally, we're going to use this summary to do something,

1:15

specifically, We're going to have it answer user questions.

1:21

So the workflow here is retrieve, summarize, and answer

1:26

Now we can use the LangChain to help us do this.

1:30

So let's start with the retrieve component.

1:32

Now, the retrieve component might consist of a LangChain component called a document loader.

1:41

Now a document loader is used to fetch and load content from various data sources,

1:46

and if some of those documents are large, we might choose to use a text splitter,

1:53

which is another LangChain component to split takes up into smaller, semantically meaningful chunks.

2:01

Okay, that's retrieve.

2:03

Now To summarize, we would use a chain, and the chain will orchestrate the summarization process.

2:11

Now, that might include constructing a prompt component to instruct an LLM to perform the summarization.

2:21

And that might also contain an LLM component to pass that request to the large language model of our choosing.

2:29

Okay, and then answer.

2:31

Well, we would build another chain and this chain might include a memory component,

2:40

so this is another component of LangChain, and that's used to store conversation, history and context,

2:46

And we'd throw in another prompt component and another LLM component to generate the answer based on the summary and the record context.

2:56

And the cool thing here is that the LLM that we use for the answer component,

3:02

may be a completely different large language model to the one we use in the summarize component.

3:08

LangChain modular architecture let's build complex workflows by combining these high level components.

## LangGraph

3:17

Okay, now let's introduce LangGraph.

3:19

LangGraph is a specialized library within the LangChain ecosystem,

3:24

specifically designed for building stateful multi-agent systems that can handle complex nonlinear workflows.

3:31

So let's consider a task management assistant agent.

3:36

Now, the workflow here involves processing user input.

3:40

So let's start there, Process inputs,

3:45

And then to this workflow we are going to allow to add tasks, we're going to be able to complete tasks, and we are also going to be able to summarize task.

4:05

So this is the kind of the architecture of what we're trying to build here.

4:10

Now, LangGraph helps us create this as a graph structure,

4:15

where each one of these actions is considered as a node.

4:21

So at tasks, complete tasks, summarize, they're all nodes.

4:25

And then the transitions between these things, that's known as edges.

4:29

Now the central mode is the process input node.

4:32

So that's where the user input comes in,

4:34

and that's going to use an LLM component to understand the user intent and to route to the appropriate action node.

4:41

Now there's another component here that's quite central to this called state, the state component.

4:49

And the state component is used to maintain the task list across all the interaction.

4:55

So the adds task node adds new tasks to the state,

5:00

the complete task node marks tasks as finished,

5:05

and then the summarize node uses an LLM to generate an overview of current tasks.

5:12

All nodes can access and modify the state allowing for contextual stateful interactions.

5:19

The graph structure allows the assistant to handle various user requests in any order,

5:25

always returning back to the process input node after the action is complete.

5:33

LangGraph Architecture lets us create flexible stateful agents that can maintain context over extended interactions.

## Comparison

5:42

So let's directly compare, LangChain and LangGraph across a number of dimensions.

5:46

Let's start with the primary focus.

5:49

Now the Primary focus of LangGraph Is to create and manage what is known as multi agent systems and workflows.

6:02

The focus of LangChain is to provide an abstraction layer for chaining LLM operations into large language model applications.

6:13

That's the difference between the two.

6:15

Now, as for. Structure, LangChain adopts no surprise here a chain structure.

6:24

And that acts as a Dag,

6:26

that is an acronym for directed acyclic graph,

6:29

Which means that tasks are executed in a specific order always moving forward.

6:35

So, for example, we start with task number one then we'd have a branch for maybe tasks number two and task three,

6:43

and then we'd come back to the central task number four.

6:47

And this process is great where you know the exact sequence of steps that are needed.

6:54

Now, LangGraph's graph structure, on the other hand, is a little bit different because it allows for loops and revisiting previous states.

7:05

So we might have state A which can go backwards and forwards with state B and State C,

7:12

and this is beneficial for interactive systems where the next step might depend on evolving conditions or user input.

7:19

Now, when it comes to components, LangChain uses a bunch and we've mentioned many of these already,

7:27

that includes memory, There's the prompt component as well, There's also the LLM component,

7:35

which is how we actually pass things to the large language model,

7:39

And there's the agent component as well that forms, chains between all of these things.

7:46

Now, LangGraph uses a bunch of different components.

7:49

So we have nodes, we also have edges, And we have states,

7:58

and these are all part of a graph.

8:02

And speaking of state. That brings us nicely to state management.

8:07

I don't think we can say that LangChain has somewhat limited state management capabilities.

8:15

It can pass information forth through the chain,

8:18

but it doesn't easily maintain a persistent state across multiple runs.

8:22

That said, LangChain does have these memory components that can maintain some state across interactions.

8:29

LangGraph's state management, I'm going to say, is more robust,

8:36

And that's because state is a core component that all nodes can access and modify,

8:42

allowing for more complex, context aware behaviors.

8:46

Let's say use cases.

8:48

Well, LangChain really excels, particularly at sequential tasks like a process that retrieves data and then processes it and then outputs a result.

8:58

Again, that said, LangChain is able to handle non sequential tasks to some extent with its own agents feature,

9:05

but LangGraph's wheelhouse that really is. Scenarios that have a much more complex nature to them.

9:15

Complex systems requiring ongoing interaction and adaptation.

9:19

For example, a virtual assistant that needs to maintain context over long conversations and handle varying types of requests.

9:27

So that LangChain and LangGraph, two powerful frameworks for building applications that make use of large language models.

9:38

All right. That's all I got.

9:40

You can go watch that LangChain video now.