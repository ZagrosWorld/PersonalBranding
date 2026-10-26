ref: [What Is Agentic Coding? How AI Agents Modernize Code](https://www.youtube.com/watch?v=PjrXaC5UsIw&list=LL&index=3)

0:00

Here's something most software teams know  about but don't always talk about. How  

0:05

developers oftent times spend more time trying  to understand existing systems than they do  

0:11

writing new code. In fact, studies show that  about 60 to 70% of developer time goes toward  

0:19

understanding context before a single change  can be safely made. That's a lot of wasted time.  

0:26

It's like being handed the keys to a house that  you didn't build. Sure, you can see the rooms,  

0:34

but you don't know why there's a light switch  in the closet or why one bathroom pipe connects  

0:40

to the kitchen. You need to figure all of  that out before you can safely renovate.  

0:47

Today we're talking about how agentic coding  is changing that and how software development  

0:54

teams are using it to tackle one of their  biggest challenges, modernization. Now,  

1:02

let's take a step back for a second. Agentic coding  means AI systems that can autonomously navigate  

1:09

and understand code bases, propose changes, and  execute tasks with minimal human intervention.  

1:16

and modernization. That means taking an existing  application and evolving it to meet new system  

1:22

requirements and use cases without breaking what's  already working. We'll be following an example  

1:29

today of how dev teams are using agentic coding,  why legacy code like Java can be tricky to change,  

1:37

and then how this impacts the dev process  overall. Let me set the scene to make this real.  

1:45

We're going to put ourselves in the shoes of  a financial services company that's running  

1:50

a large Java application. This thing handles  customer accounts, loan processing, payments,  

1:57

and reporting pipelines all in one place. A  requirement is introduced to add real time AI  

2:04

powered risk scoring so customers can get instant  loan decisions. Sounds great, right? But to get  

2:11

there, the team needs to modernize. As mentioned  earlier without breaking anything that's already  

2:17

working. And that's where it gets interesting  for our team. The challenge with modernization  

2:23

isn't actually the old legacy code itself. It's  lost understanding. Think of it like an iceberg.  

2:30

The code that you can see is just the tip. Below  the surface is everything that's disappeared over  

2:37

time. Why the loan approval process run checks  in a specific order. Why a scheduled reporting  

2:44

job runs at 2 am. Why define timing constraints  or why changing one line in a payment flow once  

2:52

froze customer accounts for 4 hours. Our team may  have not written this down. The people that built  

3:00

it could have moved on and that knowledge is  now buried under years of patches and updates.  

3:06

So let's talk about three things that make this  especially difficult for our team as they try to  

3:12

add in the new risk scoring tool. First is tangle  dependencies. Different parts of the application  

3:20

have become deeply connected over time in ways  the team never fully mapped. Change the way an  

3:27

interest rate is calculated and suddenly the  compliance reporting system starts flagging  

3:32

the wrong accounts. Why? Because two were quietly  sharing a database table that no one on the team  

3:39

knew about. Second is framework gaps. The system  runs on Java 8, which handles threading and memory  

3:49

management very differently from modern versions.  Something as routine as upgrading to Java 17, can  

3:55

surface dozens of hidden compatibility issues and  libraries that the team hasn't touched in years.  

4:02

Third is undocumented external connections.  This system connects to external credit bureaus,  

4:09

payment networks, and regulatory reporting  systems that each have their own strict data  

4:14

format requirements. Change how a single field  is formatted internally, and a nightly compliance  

4:20

report could start rejecting submissions without  anyone on the team immediately understanding why.  

4:27

This all of this right here can contribute to that  60 to 70% of developer time disappearing and it's  

4:34

why our team hasn't been able to move forward  on the real-time risk scoring that the business  

4:39

is asking for. Every time they get close, the  complexity of what might break pulls them back.  

4:45

And these are exactly the kinds of problems an  AI development partner is designed to solve.  

4:51

Rather than leaving our devs to untangle all  of that complexity manually, an AI development  

4:57

partner steps in to do the investigative work  alongside of them. Think of it as acting like  

5:03

a building inspector who can x-ray the entire  system, trace every wire, and map every pipe  

5:11

before anyone picks up a hammer. And importantly,  this doesn't happen as a one-time pass, but rather  

5:18

as part of an iterative modernization cycle.  We need to understand what exists, make a safe  

5:25

change, validate it, and then expand from there.  Modernization will look a little different for  

5:31

every team, but here's what the cycle is like for  our financial services team as they work to pull  

5:37

the loan decisioning logic into its own system.  Step one is to analyze the codebase. Our AI  

5:46

development partner analyzes the application and  builds a working model of how everything connects.  

5:52

Call paths, data flows, and hidden dependencies.  And almost immediately, it surfaces something  

5:59

that the team didn't know. Every loan application  actually triggers a very specific sequence; credit  

6:06

checks, watch list reviews, compliance validations  in a strict order that was never written down  

6:13

anywhere. Without that discovery, the team would  have separated the wrong logic. Loan decisions  

6:18

would start coming back incorrect, and that's the  kind of issue that shows up in a compliance report  

6:24

very quickly. That risk just got removed before  any code was changed. Step two is identify safe  

6:34

boundaries for change. With that model in place,  our AI development partner proposes where it's  

6:40

safe to separate the loan decisioning logic and  not just what to extract, but what depends on it,  

6:47

what it depends on, and how the new service  should communicate with the rest of the system.  

6:53

It flags edge condition, shared data, hidden  coupling. So the team isn't guessing where  

7:00

to draw the line. They're instead validating a  boundary that's already been mapped. Step three  

7:06

is to generate test coverage. Before anything  is changed, the AI development partner generates  

7:12

a broad set of tests based on what it found. Not  just happy paths, but edge cases, including credit  

7:19

check timeouts, partial application failures, and  customers getting flagged mid-process. It builds  

7:26

coverage around real behavior, not just what the  team assumed the system was doing. Is it possible  

7:34

in every scenario? No. But it's far more coverage  than the team would realistically have to create  

7:42

from scratch, especially under time pressure. Step  four is that our devs review and approve. This  

7:52

is where the developers step back in. They review  the proposed boundaries, validate assumptions, and  

7:58

check the generated tests and then approve each  step before anything moves forward. What they're  

8:06

not doing is spending weeks digging through  legacy code trying to figure out what talks to  

8:11

what. They're coming in with their judgment. Step  five is to run old and new side by side. Once the  

8:21

new loan decisioning service is introduced,  it doesn't immediately replace the old one.  

8:26

It's actually going to run next to it. The same  input, two outputs. If there's any difference,  

8:34

the AI development partner flags it instantly.  full context, what changed and where it diverged,  

8:41

so the team can fix issues early before a customer  sees it and before it hits a regulatory report.  

8:47

Now, letting AI work on a system that processes  real loan applications, one that feeds compliance  

8:54

reports, and one that regulators expect to  be right every time, that's not something a  

8:59

team should ever take lightly. This only works  if control, validation, and traceability are  

9:05

built in from the start. For any team, this  shows up in three very specific ways. First  

9:12

being human approval. Any changes, especially  those affecting reporting pipelines, have to be  

9:19

reviewed and approved before it goes anywhere and  by a developer. Secondly is full change history.  

9:27

Everything's in Git, easy to review, easy to roll  back. And lastly is no autonomous deployment.  

9:35

Devs are always in the loop before anything  goes live. These safeguards make the whole  

9:42

approach trustworthy enough for a team to use on  a system that real customers and regulators depend  

9:48

on every single day. Instead of a bunch of time  navigating old code, our dev team delivered that  

9:55

real-time risk scoring feature on schedule. The  time previously lost to legacy code archaeology  

10:02

went straight to the development work needed. So,  how is your team handling modernization right now?