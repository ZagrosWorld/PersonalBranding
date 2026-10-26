
ref: https://www.youtube.com/watch?v=X4FVEEegCbk&t=1s

0:00

There are different ways to give an AI agent the knowledge it needs to

0:02

complete a task beyond the knowledge that it just has in its training data.

0:07

So let's look at four of them, skills, MCP, RAG and memory and define which methods are best in different situations.

0:18

So let us consider that we've got some kind of web app here and we look at this webpage,

0:26

and uh-oh, this webpage is throwing error the dreaded 500 internal server error.

0:36

Okay we need to fix this.

0:38

Well the goal of an AI agent is to do just that.

0:45

We want to resolve this error.

0:48

Now I think instinctively the answer to getting some agentic help for this 500 error is just to kind of gather as much context as possible?

0:59

Then throw that into the context window from the actual agent itself.

1:05

So in this context window we might store a bunch of runbooks and then maybe we'd also pass it a bunch of dashboards

1:16

and perhaps also we'd have a little bit of customer history in here as well

1:21

and just throw it in the context window and then let the AI agent figure out how to resolve this error.

1:30

But that can be quite an ineffective means to resolve an error like,

1:35

this because there's plenty of scope for this AI agent to kind of get lost or to go down dead ends

1:41

or just act in a generalized way that doesn't really represent how this specific checkout page actually works.

1:49

So just throwing context into the fire it might not be the best way to go. Perhaps a better approach would be to use...

1:58

Skills or MCP or RAG or memory maybe all of the above,

2:04

but how, well i'm going to take these one at a time as to how we can get this web page resolved with this AI agent

2:12

and let's start with the first one which is to use agent skills.

2:19

Now, an agent skill is really just kind of a set of instructions that we can hand to the agent.

2:27

Doing one particular kind of task.

2:30

So sometimes it might also have a bit of code attached as well.

2:33

Now it might list a procedure, like the steps to follow, along with some judgment about when to follow them,

2:39

and the agent only pulls the skill in when the task actually calls for it through something called progressive disclosure.

2:47

So for this checkout error we've got here, we might give the agent a special skill that we have created.

2:53

Let's call this the triage skill.

2:57

And that skill lays out the run book.

3:00

So maybe it says, first of all, we need to take a look at the error rate.

3:07

That's the first thing we need do.

3:09

And then once we've done that, the skill says the next thing to do is to check on the status of the recent deployments.

3:17

So these are the steps to follow.

3:19

But beyond the steps, to take, a good skill can also carry a bit of judgment as well.

3:24

Like, when the agent should stop.

3:26

Poking around on its own and instead it should escalate to maybe a actual human to help with the problem.

3:35

Now without this triage skill the agent probably wouldn't know to do all of these things,

3:41

because this information is not sitting in the model's training data anywhere,

3:47

so a skill gives the agent a clear procedure and maybe a bit of judgment about how to run it. But, it kind of stops there.

3:56

The skill can tell the agent to go and check the the error rate but the agent

4:01

still can't necessarily reach the dashboard to actually read that error rate in the first place.

4:07

So one way to deal with getting that error rates and stuff like that is to use MCP, that's the model context protocol.

4:16

It can connect the agent to the outside world so it can actually go out and do things.

4:22

Now, the way it works is there is a standard MCP protocol sitting between the agent and whatever it needs to reach.

4:30

Now the agent itself, that is considered the MCP host and each system it wants to talk to that sits behind an MCP

4:43

server.

4:45

So...

4:45

This model on its own maybe hasn't got a clue how to say query a particular backend that has a logging stack,

4:53

but the MCP server for that logging stack does know how to connect to it

4:58

and it exposes that as something that the agent can then call.

5:01

So if we go back to my 500 error here, the skill that's said to check the error rate.

5:08

Well, with MCP, the agent could reach all of that information so it can get hold of all of the

5:15

logs by performing an MCP call.

5:18

It can get hold of the metrics as well by doing the same thing and it can read the error rate for real.

5:27

Right so getting the error rate is is solved by MCP.

5:31

We're calling out to another service but what the agent still doesn't know yet

5:36

is well it doesn't really have any real knowledge of how this particular set up for this webpage behaves

5:41

like what's normal or what the dependencies are and what's maybe caused some of these issues before.

5:49

So where does that knowledge come from?

5:51

Well, you probably guessed it.

5:53

It comes from the other two things on my list here.

5:55

So let's start with RAG.

5:58

This is

6:00

Retrieval Augmented Generation.

6:03

And the idea is instead of stuffing everything into the context window up front,

6:08

the agent is just gonna pull in the information that it needs,

6:11

some sort of relevant piece of information from some outside source, and to only do it when it actually needs it.

6:18

So for our checkout error, we might point RAG at a collection of our own documents.

6:26

So these might be like

6:28

manuals or dependency maps, stuff like that,

6:31

and then the agent gets to ask its question and then RAG is going to retrieve the matching pieces by

6:42

performing something called a semantic search and relevant

6:46

matching chunks then they get returned back to the agent's context window. That's RAG.

6:56

And then...

6:57

The last one to talk about is talking about memory.

7:03

And memory at first glance sounds quite a bit like RAG,

7:07

where the agent pulls in relevant pieces of knowledge when it's needed, but there is a difference between these two things.

7:15

And the difference is where the knowledge comes from.

7:18

So RAG it reads documents which are stored in a vector database.

7:23

And those documents were put in that vector database by a person, like they were stored there deliberately.

7:29

But memory is the stuff that the agent has picked up itself and kind of stored

7:34

for later from things that have happened previously.

7:39

So the agent can look back at some kind of memory like previous error situations.

7:45

Maybe last time this exact error happened the real cause was not

7:49

something that was documented in the the run book over here and it kind of had to get worked out the hard way.

7:55

Well that memory can tell us what that hard way was.

7:59

And when this pesky 500 error is finally fixed, then the memory can also write back what the fix actually was.

8:08

So the agent has that for next time.

8:11

So basically experience is building up here in the agentic memory.

8:17

So that is all four and a rough rule of thumb on when to use each one.

8:24

Well, if it's knowledge that somebody has written down That's RAG.

8:30

If it's knowledge the agents picked up from experience, that's memory.

8:36

If its a procedure to follow something repeatable, that is an agent skill.

8:42

And if an agent needs to go and actually look something up in the world without using proprietary code, that can be MCP.

8:52

So tell me, does that reflect how you incorporate knowledge with AI agents?

8:56

Let me know in the comments.