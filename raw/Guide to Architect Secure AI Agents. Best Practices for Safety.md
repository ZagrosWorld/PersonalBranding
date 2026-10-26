
ref: https://www.youtube.com/watch?v=UMYtqHptYvA&t=607s

0:00

AI agents are all the rage. These systems are able to perceive context, reason over goals and

0:06

constraints, and take actions through tools and services. Some have called them models, using tools

0:13

in a loop. Making agents even more powerful is their ability to do all of this autonomously,

0:20

without human intervention. Just tell the agent what you want done and it will figure out the

0:25

details and make it happen. But with that kind of power also comes considerable risk. We need to

0:30

make sure these things are true, that they operate within explicit boundaries, that they

0:37

provide observable traces of the decisions that they make and the actions they take. In other

0:43

words, they need to be secured to make sure that they aren't leaking data or have been hijacked by

0:48

an attacker. They need to be governed so that they're reliable and operate within the context

0:54

we expect. And they need to be audited to ensure compliance with organizational policies and

1:00

regulatory requirements. IBM and Anthropic recently released a guide to architecting secure

1:06

enterprise AI agents with MCP. I think you're going to find it interesting. In this video, we're

1:12

going to do a dive into that document to discuss the risks with AI agents and how you can address

1:18

them with secure architecture principles. When we're talking about agents, there's a paradigm

1:22

shift that we have to consider. The paradigm shift I'm talking about is one where we move from more

1:28

deterministic kind of logic, where everything, if you give it a single set of inputs, you'll always

1:35

get the same outputs, to a more probabilistic type of system where it's based on probabilities and

1:41

statistics. So the pattern might resolve to one answer in one case, and even with identical inputs,

1:47

we might get a different decision in another case. So it's dynamic decisions. Also we're moving from

1:54

a static environment to a more adaptive environment. And this adaptive environment

2:01

is one that learns over time. It evolves its behavior based upon interaction and based upon

2:07

human feedback. If we give it a thumbs-up, it will do more of the same thing. And we move also from a a

2:13

mindset of code first—I need to implement this thing, write the code, come up with the recipe—to

2:20

one of evaluation first. This is now the main thing that we're focusing on. With the evaluation, it's

2:26

less about implementation details and a lot more about measurement of outcomes and seeing if

2:31

those outcomes are moving us closer to the endgame, the goal that was stated for this particular

2:37

system. All of this needs a an agent development lifecycle. We need a way

2:44

that is structured that we approach all of this. So how would we do that? Well, it's fairly obvious—there

2:50

should be—that we do something that involves building and then managing the system. So

2:55

we're going to start off with planning the system, then we're going to move to coding, then we're

3:01

going to move to testing. So that's pretty much the build part of this system. And then we're

3:07

going to go from there to debugging and deploying and monitoring and

3:14

then ultimately back into planning again. So this is monitoring the system and managing it. So we

3:21

have a structured way to look at all of this. And we do this across a DevSecOps approach. DevSecOps

3:27

means, if you know about DevOps, in that case we're taking the development aspects and integrating

3:33

them with the operational aspects. So we don't just write the code and then throw it over the

3:37

wall; we're involving operations throughout the process and giving away to integrate those

3:43

things. With DevSecOps, now I'm inserting security at the beginning and the middle and the end. So

3:49

security is something that is preserved throughout. Ultimately we want agents that are

3:55

going to be safe. They're going to be reliable. They need to be secure and they need to be

4:01

aligned with the organization's goals. Let's take a look at the security threats that an agent

4:06

could potentially face. Right off the bat, an agent is going to extend our attack surface.

4:13

It's going to expand it. In other words, every new technology does that to us; an AI is no different.

4:19

So we've got the AI portion of the agent that now is something someone could attack. But there's

4:24

also the MCP protocol. That's the thing that allows agents to talk to tools and other services.

4:30

That's yet another potential attack vector. We could also have a case of excessive access or

4:37

excessive agency, where the agent has more control and more access to things than it needs. It could

4:43

also be the case that the agent takes it upon itself to escalate its own privileges, which we

4:48

don't want it to do, unless that's something that we intended. The agent could leak data. We need to

4:54

make sure that doesn't occur. The agent could be prompt-injected. So that's our number one attack

4:59

type against large language models. A prompt injection is where someone injects commands into

5:04

the system and kind of cake takes control of it remotely through those commands. It could also be,

5:10

if we're not really careful, an attack amplifier. An agent, because it's operating autonomously and

5:16

has certain capabilities, if it becomes compromised, it's just going to operate on light

5:21

speed and do all of this in a way that we may not be able to control. So we also ultimately have to

5:27

make sure that we don't drift out of compliance, that we stay in the area of where we

5:34

need this thing to be. So those are the threats. What are we supposed to do about those? Well, we'll

5:39

start off with system controls. What kinds of things do we need to have? Well, first of all, I

5:44

want this thing tightly controlled. I need it constrained. I need it operating within the

5:49

boundaries that we expect it to operate within. I want it permissioned. We use this concept of

5:56

roles-based access control. We need to assign roles to these agents as well and not let them do

6:02

things that they shouldn't be doing. RBAC could also—doesn't mean this to most people, but I often

6:07

think of in terms of risk-based access control. We give you only the amount of access control that

6:12

you need, the amount of access that you need based upon certain levels of risk and and how high-risk

6:18

is what you're doing going to be. And then we want it sandboxed. Have the agent operate within that

6:24

sandbox so that when it does things and gets outside, it can't do more damage. What are the

6:30

design principles then that we can apply to these system controls? Well, we need to consider what is

6:36

acceptable agency. What are the things that we want this agent to be able to do, and what are the

6:41

things we don't want it to be able to do? We need it to be interoperable. It has to interoperate and

6:47

integrate with lots of different tools if it's going to be effective. But we need to know what

6:51

those tools are and what those tools are ultimately going to do, because those things

6:55

create downstream risk for us. We need to make it secure by design. Security is not something that's

7:02

done well if you bolt it on after the fact. It needs to be in there right from the start. It

7:08

needs to align with the business goals and meet the business objectives. We also need to make sure

7:15

that this thing mitigates risk. It's going to introduce new risk. We certainly don't want it to

7:20

introduce more risk than we have to. So be able to do that as much as we can. We're going to

7:26

continuously observe the reasoning and govern for compliance actions. We need to be able to know

7:32

and have oversight into what this thing is doing, because it's operating autonomously and we need

7:38

some checks and balances in place. We need to understand what the key performance indicators

7:42

are and make sure that we're mapping to those. The business will tell us what those are, and make

7:47

sure we're in alignment. And then we need to have boundaries. The principle of least privilege, which

7:52

I've talked about many times before. The principle of least privilege is a system can only have

7:57

access or a person can only have access to just what they need to do their job and nothing more.

8:03

And the instant they don't need it, we take those accesses away. So we need to be able to implement

8:08

those boundaries and, and really lean into that principle of least privilege, especially when it

8:13

comes to agents. It's never been more important than it is now. And then ultimately, I'm going to

8:19

say, we need a human in the loop. I keep talking about oversight, this is where the oversight comes.

8:24

Now let's talk about a security framework that embodies and encompasses those kinds of design

8:31

principles that I just talked about. We're going to start off with identity and access management.

8:36

So I'm drawing a person here, but we actually also have to consider nonhuman identities.

8:42

These nonhuman identities are what the agents are. And they need to have their own unique credentials,

8:49

their own logins, their way of us making sure that they are uniquely them. And if something

8:55

happens, I want to go trace it back to which agent was the one that was misbehaving. Just like with

9:01

users, they shouldn't be sharing passwords. Agents shouldn't be sharing credentials, they should be

9:06

unique. We want just-in-time access, that is, the give them, this agent, the

9:12

ability to do the thing it needs to do, and then take that away if it no longer needs to do it. So

9:17

it might even be time based. So you have this only for a few minutes or a few hours or a day or

9:22

something like that. We're going to do roles-based access control. So we're going to assign certain

9:28

roles to agents, just as we do with users, and make sure that those agents are in conformance to that.

9:35

And then ultimately I need to audit all of this. In other words, be able to go back and see if I

9:41

did all of these other things correctly. So that way I have oversight. Now, the next piece we're

9:47

going to talk about is the data and the model. So we can think about this as something where we've

9:54

got a a user that might be trying to come in and hit our AI system, and if they're

10:01

trying to get that directly, then they could send a prompt injection or all kinds of other things

10:05

in. What I'd rather do is instead of having them go directly, I'd rather have them go through an AI

10:13

uh, firewall or a proxy or a gateway, however you want to think about this. Have them come through here,

10:19

have it examine the policy, have it look for the the prompt injections and things of that sort, and

10:25

then it hits the AI. That's how we can secure a large language model. But also we could do this

10:32

for MCP, for the the protocol where we've got an agent talking out

10:39

to a tool or a service. We could have it come through this same firewall, this same proxy. We

10:46

could be looking in this case, for instance, for data loss prevention. If we see data coming back

10:52

out of the system that through an MCP call, that might be something we'd want to know about. And I

10:57

gave an example here already of prompt injections that we might want to be detecting there. Now, the

11:03

next one that we're going to take a look at then is the threat case. So we've got these threats

11:08

that are sitting out here. We need to be able to detect those threats in real time. That means I

11:15

need monitoring capabilities that are seeing what the agents are doing, seeing the tools that

11:20

they're calling, the services that you're that they're using, and seeing what the effects of

11:24

those are. And being able to look over time and understand if it's doing something that's

11:29

abnormal, if it's getting too much access, if it's downloading too much data, if it's changing things

11:34

that it shouldn't be. So I need to have alarms in place that will detect that. Then, that's

11:40

reactive. We also want to be proactive. I need to be able to do threat hunting. I want to go out and

11:47

imagine certain things. Imagine a hypothesis and come up with that and see what if this might be

11:53

happening, and then be able to go out and see if that's happening. So be proactive about looking at

11:58

the security of these agents. And then finally, I want to be able to assess the

12:05

risk of these systems. I want to be able to to see what kinds of of assessment. So as

12:12

I just said, we have to see what kind of risk is this system exposing us to? I want to understand

12:18

what the agent is doing, what it's able to do, where its limitations are, where it's going beyond

12:24

those limitations. I also mentioned earlier that we want security across the entire uh, agent

12:31

development lifecycle. And then, to monitor this system, which is a part of the

12:38

detection. But it's also looking for other things like configuration drifts. If these agents are

12:43

doing operations on the system itself, they may change some of their own parameters. We want to

12:48

make sure that the model doesn't drift over time. We want to make sure that the configuration of

12:52

the system doesn't change over time in ways that are unexpected. And also look at their access

12:57

patterns. What is this agent doing, and is it doing the right things or not? AI agents have tremendous

13:03

potential to improve productivity and find solutions where previously there were none, but

13:08

they also extend the attack surface and if we aren't careful, amplify risk. The good news is that

13:15

solid guidance exists in the form of the collaboration from IBM and Anthropic that deals

13:20

with architecting secure AI agents, which is linked in the description below. For those who get

13:25

it right, agents will be the competitive differentiator. And for those who don't, well, you

13:31

don't want to think about that.

All

From IBM Technology