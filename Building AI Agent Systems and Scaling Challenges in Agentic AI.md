ref: [Building AI Agent Systems and Scaling Challenges in Agentic AI](https://www.youtube.com/watch?v=fCHe_fOqlYA)

0:00

Agents are easy to demo and surprisingly hard to scale.

0:04

It's now easier than ever to build a working demoable agent that can complete meaningful tasks end to end,

0:10

which naturally leads to the next obvious question, why not just scale it?

0:16

More steps, more tasks, less supervision.

0:19

But before we push that further, we need to take a closer look at what actually changes when you start scaling agentic systems.

0:27

And how scaling agents is not quite as simple as it seems.

0:31

In traditional software systems, scaling is a well-understood problem.

0:38

As demand grows with more users, more requests, more data, you add.

0:43

This can happen in many ways, such as horizontally by adding machines or

0:49

containers, or vertically by increasing CPU, memory, and storage.

0:57

But fundamentally, more users means more infrastructure, which results in the same behavior.

1:04

Agentic systems break this pattern.

1:06

Yes, they require infrastructure scaling, but when people talk about scaling agents, they're often mixing two different ideas,

1:14

traditional scaling of handling more requests and expanding capabilities to enable the system to do more.

1:22

And it's the second one that changes everything.

1:26

The scaling we're going to talk about here is making these AI systems work

1:30

reliably across wider scopes and more complex tasks.

1:35

To understand why this matters, let's look at how agents actually operate.

1:40

Most agents follow a simple loop.

1:44

They plan the tasks into steps, execute by using tools to act, remember and store relevant context to memory.

2:00

And reflect on any actions to evaluate what worked and what didn't.

2:07

For narrowly-scoped tasks, this works remarkably well.

2:11

The problem is bounded.

2:12

The system makes a few decisions and completes the task and stops.

2:17

With this success, we naturally decide to scale it.

2:20

Maybe you want to expand into another domain or to a new suite of features users have been requesting.

2:27

At first glance, this seems like a straightforward extension.

2:31

Just give the agent more tools, more knowledge, and broader responsibilities.

2:35

That's where we hit the first large challenge.

2:38

While the agent loop doesn't change, the cost of each execution does.

2:45

For a narrowly-scoped task, the agent might plan a few steps, make some tool calls, and complete in a handful of seconds.

2:52

Token usage is small, and latency is not very noticeable.

2:56

But as you scale, planning takes longer.

3:01

Execution becomes more demanding as the agent has to decide between more possible tools and actions.

3:08

Memory grows, increasing the context passed into every step and requiring more effort to fight through the noise.

3:16

Reflection also becomes more expensive and less reliable as more context begins to dilute useful signals.

3:24

What used to be quick, cheap interactions no longer scale cleanly.

3:29

Latency and costs scale non-linearly, as each decision requires more context,

3:34

more reasoning, and more careful selection between actions.

3:39

It's not just that we have added more features, we've multiplied the complexity

3:43

of decisions the agent has to make to complete even simple tasks.

3:49

The immediate consequence is simple.

3:51

Scaling agentic systems increases the cost per decision, and ultimately, the cost per successful.

3:59

outcome.

4:02

Now let's assume you're willing to pay these costs.

4:05

You are still not in the clear.

4:07

Something more subtle and more dangerous happens next.

4:11

Let's illustrate this with a simple example of a travel agent.

4:20

You say, book me a trip to Washington.

4:23

The agent gets started by building its plan for your upcoming trip to Washington, DC.

4:28

It executes tools to find flights, book hotels.

4:37

And organize transportation.

4:42

And all of these execute successfully.

4:45

A few minutes later, we have this great trip fully planned and ready to go.

4:50

But the initial assumption was wrong.

4:53

The model misinterpreted the request Washington as Washington, DC when

4:59

you actually met Washington State nearly 3,000 miles away.

5:03

And now that assumption drives the plan, influences the execution, and gets written into memory.

5:09

This tiny error...

5:12

poisoned the entire interaction, not just wasting money, but wasting your time.

5:18

This is the key shift.

5:20

Failures are not isolated, they propagate.

5:23

The system didn't just make a silly little mistake, it spread that mistake across time.

5:29

This is dangerous because as agents scale, they make more decisions under uncertainty, not less.

5:36

And because the system is operating autonomously, there may be no natural

5:40

checkpoint where a user could come in and easily correct it.

5:46

So let's take a step back.

5:48

As we've discussed, scaling agents is not something we can treat as simple extension.

5:53

It requires architectural changes.

5:56

A single agent doesn't scale well because it owns everything, every decision, all memory.

6:03

As that scope grows, the context becomes noisy, state becomes hard to

6:08

manage, failures cascade easily and per task cost continues to rise.

6:15

This is not a model limitation, but rather a consequence of how responsibility is distributed.

6:21

The core issue here is ownership.

6:24

When a single agent is responsible for everything, every decision becomes

6:28

more expensive, more complex and more fragile.

6:32

There are no clear boundaries or separation of concerns.

6:35

The limiting factor is less the capability of the model.

6:39

And more how much each agent is responsible for.

6:43

That's what determines whether the system scales.

6:46

In other words, it's a systems design problem, not a model capability problem.

6:52

Imagine a company where every single decision, let's say engineering,

6:59

marketing, hiring, support, all has to go through one person.

7:06

As the company grows, even simple decisions take longer and longer because the person has to understand more context,

7:14

consider more factors, and switch between specialized domains.

7:20

Agents are the same way.

7:22

When responsibility is centralized, the bottleneck isn't the effort but the growing cost of making each decision.

7:30

So what do we actually do about this?

7:33

Moving away from a single agent, We decompose the system.

7:37

Into multiple components with bounded and distributed responsibility.

7:46

Each component operates with less context, makes fewer decisions, and has a narrower scope.

7:53

Together, they form a system where individual decisions are cheaper, faster, and easier to reason about,

8:00

while complexity and failures are contained rather than compounded.

8:06

This is where multi-agent systems begin, as a consequence of scaling correctly.

8:12

By distributing responsibility and decomposing components, we begin to

8:17

regain control over decision size, cost, latency, and failure propagation.

8:24

Once we move into the multi-agent design space,

8:27

we introduce a central challenge of managing how agents coordinate, share work, and manage dependencies.

8:35

As systems grow and evolve, you must decide how to scale their capabilities.

8:43

One path is horizontal, introducing new agents to take on distinct responsibilities.

8:50

This makes new capability easier to access and reuse,

8:54

but as the system grows, coordination becomes the limiting factor and communication overhead increases quickly.

9:03

The other path is vertical, increasing the capability of individual agents through additional tools or subagents.

9:10

This reduces the need for coordination but can increase latency and complexity concentrated in each agent.

9:20

Realistically, this shows up as a question of capability placement.

9:23

Should a new capability live as its own agent or be embedded within an existing one?

9:30

Let's consider a research assistant agentic system.

9:37

We have a central coordinator agent and sub-agents for retrieving documents,

9:45

refining search queries, and finally for synthesizing the results.

9:56

If we want to introduce fact checking, one option is a dedicated agent that evaluates outputs across the system.

10:07

This works well because fact checking is a distinct reusable capability with its own logic and policies.

10:15

Separating it keeps responsibilities clear, but requires an additional coordination step.

10:22

In contrast, consider adding the capability rank and filter retrieved results to get more relevant documents.

10:32

This is best embedded within the existing retrieval agent because the

10:36

capability is tightly coupled to the existing agent's retrieval process and depends on shared context across steps.

10:45

Splitting it into a separate agent would introduce unnecessary coordination and kind of fragment the decision process.

10:52

So there's a trade-off.

10:53

Systems that scale more horizontally must invest more effort at the coordination layer.

10:59

Systems that scale vertically must manage growing complexity and cost of these individual agents.

11:06

In both cases, complexity from scaling to new capabilities is shifted.

11:12

The decision really comes down to how expensive coordination will be versus

11:18

how much complexity an agent can reasonably absorb.

11:21

A useful rule of thumb is to split capabilities when they are reusable and independent,

11:27

and embed them when they're tightly coupled and context-dependent.

11:32

In practice, agentic systems that will actually scale are those that balance these forces

11:38

and deliberately choose where the complexity accumulates in coordination,

11:43

in individual agents, or in the structure that connects them.

11:48

At every stage, scaling introduces a new constraint.

11:53

Cost rises, latency increases, failures propagate, and coordination becomes harder.

11:59

Scaling AI agents doesn't just amplify capability, it amplifies everything in the system at once.

12:06

The teams that succeed are those who understand these challenges and

12:10

constraints and make deliberate architectural decisions about what is allowed to scale and what is kept bounded.

12:18

All of this might sound like a lot of problems.

12:21

But it's actually where the opportunity lies because once you understand how decisions flow through your system,

12:27

you can shape how those decisions behave at scale.

12:32

The teams that win won't be those with the most capable agents.

12:36

They'll be the ones that design systems where decisions are bounded, costs are

12:41

intentional, and intelligence compounds instead of collapsing.

12:46

The goal in scaling agentic AI is to design systems that can survive.

12:50

And benefit from their own successes.