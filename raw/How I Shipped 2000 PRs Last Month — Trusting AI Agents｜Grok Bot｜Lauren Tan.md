ref: [How I Shipped 2000 PRs Last Month — Trusting AI Agents｜Grok Bot｜Lauren Tan](https://www.youtube.com/watch?v=NjoZoUm85x0) 
### Chapter 1: The role of trust in agents

0:01

1 second

Hi, my name is Lauren. You might know me as Potato OnX. And I work on Grockbot at

0:07

7 seconds

SpaceX AI. So, last month I did something pretty crazy.

0:13

13 seconds

I shipped 2,000 pull requests to production.

0:19

19 seconds

A lot of how I'm able to do this is through trust. Um, and I think a lot about trust in terms of how I can trust

0:27

27 seconds

my agents to produce high quality work even when I'm not there. And my argument and thesis for this talk today is that

0:36

36 seconds

if you set up your environment for your agents really really well, you can end up with something that looks more like a

0:45

45 seconds

personal or even team software factory where you're producing very high quality code at much greater rates than before.

0:56

56 seconds

Uh but I'm not a fan of the term software factory. I like the analogy of a Michelin kitchen better where you know

1:05

1 minute, 5 seconds

um as technologists we're not really producing we're not mass producing a product on an assembly line but the work

1:13

1 minute, 13 seconds

that we do looks very creative. It's very um you know it's the act of building a product and it's art in some

1:20

1 minute, 20 seconds

sense. So, you know, even though with agents, we're not cooking the indivi individual components that go into the

1:29

1 minute, 29 seconds

product anymore, um, we're still responsible for the final outcome and thinking about our

1:37

1 minute, 37 seconds

kitchen setup, right? Because depending on how you set up your line cooks, your sue chefs, you know, the kind of

1:44

1 minute, 44 seconds

equipment they have, the kind of training they have, you know, dishwashers and the ratio, I guess, of

1:51

1 minute, 51 seconds

line cooks to dishwashers. Um, all of these ingredients go into making the final product. Um, and I think this

2:00

2 minutes

analogy is really apt. So, uh, I wanted to talk a little bit about

2:07

2 minutes, 7 seconds

a story before we begin where six months ago when I first joined Cursor before we

2:14

2 minutes, 14 seconds

were a part of SpaceX AI, I obviously had, you know, no agent skills to to use, right? I just joined the company.

2:22

2 minutes, 22 seconds

It was um a fresh code base and a fresh product that I was working on.

2:28

2 minutes, 28 seconds

So at the time um cursor was building the replacement for the cursor IDE which

2:36

2 minutes, 36 seconds

is the new agents window and uh before I joined the cursor agent window had quite

2:42

2 minutes, 42 seconds

a lot of performance issues. Um and my manager at the time asked if I was able to help them. Um and since I had spent

2:51

2 minutes, 51 seconds

some time on the React team before I joined Cursor uh it seemed like a good fit. Uh but when I first started I

3:00

3 minutes

quickly realized how manual this process was. Uh obviously I have done performance work before. Um but at the

3:08

3 minutes, 8 seconds

rate at which pull requests were being landed it was just it felt almost an insurmountable wall of pull requests

3:16

3 minutes, 16 seconds

that just kept coming in and I had no idea whether or not the performance of the app would be regressing. Right? So a

3:25

3 minutes, 25 seconds

lot of my early time on the cursor team was spent looking at uh Chrome dev tools and the performance and doing

3:33

3 minutes, 33 seconds

performance traces and taking heap snapshots.

3:37

3 minutes, 37 seconds

Uh and it was extremely extremely manual. It was it it was so manual it it

3:44

3 minutes, 44 seconds

got to the point where um I just got really frustrated and started to think about you know wait we have agents what

3:51

3 minutes, 51 seconds

am I doing? And so I started thinking about verification skills where you know what if my agent could actually run the

4:00

4 minutes

application itself and take the traces for me, understand the traces and find the hot spots and basically hill climb

4:07

4 minutes, 7 seconds

you know to uh better uh performance in our application automatically.

4:14

4 minutes, 14 seconds

And throughout the last six months uh of being at Cursor in SpaceX AI, you can really see that my product PD has skyrocketed.

4:24

4 minutes, 24 seconds

And you know, I never set out to ship 2,000 pull requests a month. That was not a goal of mine at all. But I

4:33

4 minutes, 33 seconds

realized that all of the skills, all of the tools and and codebased changes I were making laded up to this idea of

4:41

4 minutes, 41 seconds

trust. you know, I didn't know it at the time, but um I had this thought in the back of my head head, which was, you

4:49

4 minutes, 49 seconds

know, I am the bottleneck and I need to be able to take all of the knowledge that I have as an engineer and impart

4:57

4 minutes, 57 seconds

them into into my team of agents so that I didn't need to uh be the blocker for

5:03

5 minutes, 3 seconds

everything. And um you can clearly see that it's it's paid off.

5:11

5 minutes, 11 seconds

So I think it really comes down to trust.

### Chapter 2: Verification skills

5:17

5 minutes, 17 seconds

Um but how exactly do you build that trust and where do you start if you are you know wherever you are in your

5:25

5 minutes, 25 seconds

journey of using agents. So uh when I started obviously I was in this category you know in the one to one to five range

5:35

5 minutes, 35 seconds

where um you still feel like you have to babysit every chat uh and end

5:41

5 minutes, 41 seconds

conversation and you're just constantly course correcting you know you're intervening you're correcting your agent

5:48

5 minutes, 48 seconds

so that it does the right thing. Um, and if you're not there, basically nothing gets nothing happens and the agents do

5:57

5 minutes, 57 seconds

the wrong thing. And I would actually argue that this part, this phase of, you know, using agents is actually the

6:04

6 minutes, 4 seconds

hardest to get out of because it's not always very clear how exactly you get out of it. And, um, again, it just comes

6:13

6 minutes, 13 seconds

down to trust. um you know the reason you're unable to go from one one or one

6:20

6 minutes, 20 seconds

to five agents to something more like a 100 um is because you don't have trust in your agents work yet. So if you don't

6:27

6 minutes, 27 seconds

have trust and you try to spawn a 100 sub agents or agents, you're going to quickly find that you're just going to

6:34

6 minutes, 34 seconds

get a ton of slot pull requests and you know a bunch of regressions and a bunch of bugs shipped and no one's going to be very happy with that.

6:44

6 minutes, 44 seconds

So that begs the question, how do you trust your agents more?

6:51

6 minutes, 51 seconds

So for me it came uh it it really started when I uh like I said I meant I

6:58

6 minutes, 58 seconds

joined the cursor team and I was starting to work on performance where I realized the need for verification.

7:06

7 minutes, 6 seconds

So when I say verification uh there are sort of levels to that uh because um you

7:12

7 minutes, 12 seconds

know on the I guess the lower end of the scale for verification you have things like um the verification skills that I

7:20

7 minutes, 20 seconds

talk about where you teach your agent how to run your application um you know and use things like the Chrome DevTools

7:28

7 minutes, 28 seconds

protocol or whatever other protocol that you have for debugging and teach them how to

7:35

7 minutes, 35 seconds

um you know debug the application take performance traces um take heat snapshots and so on. Um and

7:44

7 minutes, 44 seconds

then on the opposite end of spectrum of the spectrum which is much much harder and still very much an open question is

7:51

7 minutes, 51 seconds

like more formal verification where you know maybe you rely on formal methods or

7:59

7 minutes, 59 seconds

you know languages like lean or TLA plus uh to do you know verification so that you can check that you know your

8:08

8 minutes, 8 seconds

business level or business logic uh invariance are you

8:13

8 minutes, 13 seconds

are always um true um and that um uh you can formally verify that your

8:21

8 minutes, 21 seconds

application is always in a correct state. Uh but I would say that you know even if you don't have um the ability to

8:29

8 minutes, 29 seconds

run formal methods and very few people really do um that with verification skills you can get very far. So when I

8:38

8 minutes, 38 seconds

joined cursor uh and started to work on the cursor agent window, the first skill that I built was the skill called

8:45

8 minutes, 45 seconds

control glass which is a verification skill that teaches the agent how to um run the application and take traces like

8:54

8 minutes, 54 seconds

I mentioned and it does that through uh the chrome dev tool protocol.

9:01

9 minutes, 1 second

Um, something interesting about that skill is, uh, and I kind of iterated my way to this. Uh, it didn't start out

9:08

9 minutes, 8 seconds

this way. Uh, but the control, uh, the control or verification skill really has

9:16

9 minutes, 16 seconds

two components to it. Um, the first part is obviously a CLI. So you want your

9:24

9 minutes, 24 seconds

agents to be able to reproducibly um be able to run the application and collect traces and collect evidence that

9:33

9 minutes, 33 seconds

you know empirical evidence that you know code is working uh that your performance bar is being met. Um, and

9:41

9 minutes, 41 seconds

rather than have your agents create scripts every time, um, you know, that can differ between agent sessions, uh,

9:49

9 minutes, 49 seconds

you can actually in you can actually create a CLI that's within the skill directory and then your agents will just

9:56

9 minutes, 56 seconds

use that every time. And then of course you need to actually invest in it and make it good so that it can handle all

10:04

10 minutes, 4 seconds

sorts of different use cases um and um be able to uh you know run the application uh correctly.

10:15

10 minutes, 15 seconds

Uh another thing that's also really important is uh this idea of a feature map. So a feature map really is um

10:25

10 minutes, 25 seconds

something that I kind of coined I guess where uh you know we started using these control skills within cursor. Then we

10:33

10 minutes, 33 seconds

quickly realized that you know a Slack report would come in and a user would post a very vague screenshot right like

10:40

10 minutes, 40 seconds

a very small slice of the UI and just like three question marks and the agents using our control skills just no idea

10:48

10 minutes, 48 seconds

like it could run the application but it was just guessing at what exactly the the user meant and so I had this idea to

10:55

10 minutes, 55 seconds

create something called a feature map um which is I guess kind of inspired by like a site map Um it essentially is a

11:06

11 minutes, 6 seconds

uh form of materialized memory. You know like how exactly does your application work? What features does it have? How do

11:13

11 minutes, 13 seconds

does a user reach it? Um you know in terms of keyboard shortcuts or what DOM elements to click on uh you know things

11:21

11 minutes, 21 seconds

like that and what all the different features do. Um and uh they are these

11:29

11 minutes, 29 seconds

this feature map is stored in the skill itself. um in the codebase as part of the skill directory and we have an

11:36

11 minutes, 36 seconds

automation that uh maintains this feature map as well.

11:41

11 minutes, 41 seconds

But when we combined the CLI and the feature map, we quickly realized that um this combination was very very powerful because now agents could not only you

11:50

11 minutes, 50 seconds

know reproducibly control the application and pick traces but it could also understand uh requests that came in

11:58

11 minutes, 58 seconds

from internal users as well as external users. And so we very quickly realized

12:05

12 minutes, 5 seconds

that the control verification skills were so useful that they've become more or less uh critical infrastructure for

12:14

12 minutes, 14 seconds

our team and we constantly uh maintain it. But the ability for an agent to verify its own work is extremely

12:22

12 minutes, 22 seconds

powerful and uh we have um spent a lot of time on this skill and it's very very powerful for building that trust.

### Chapter 3: Engineering agent skills

12:33

12 minutes, 33 seconds

Um in addition to verification of course uh you want uh because ver cor verification is really about

12:41

12 minutes, 41 seconds

correctness. Correctness to me is really about does the thing does the feature or code do the thing that you want it to

12:50

12 minutes, 50 seconds

do, right? Like does the you know the the check out button does it actually check out the card. Um verification is

12:58

12 minutes, 58 seconds

really important for that because you get empirical evidence that this feature actually works but it doesn't tell you

13:04

13 minutes, 4 seconds

much about you know the performance or uh the code quality of that feature. Um, and that's where you start thinking

13:13

13 minutes, 13 seconds

about skills that teach agents to work like real software engineers.

13:18

13 minutes, 18 seconds

So, um, I've built a plugin called PAC. Um, I'm not going to talk about the plug-in

13:26

13 minutes, 26 seconds

too much today, but um, a lot of the inspiration for that plugin, uh, which is a collection of skills that I've

13:33

13 minutes, 33 seconds

created are inspired by the kind of workflows that I personally have used as

13:41

13 minutes, 41 seconds

my in my time doing software engineering for all sorts of different types of tasks. So debugging, you know, uh

13:49

13 minutes, 49 seconds

feature development, prototyping, there's a whole bunch of different playbooks and skills that ship in PSA

13:56

13 minutes, 56 seconds

that teach your agents how to write code the way that you want them to. And you know this is where uh you know the more

14:04

14 minutes, 4 seconds

experienced engineers on your team can really contribute to set up a team repository of skills that um just make

14:14

14 minutes, 14 seconds

your agents a lot smarter. Um, and when you combine those skills with uh

14:21

14 minutes, 21 seconds

verification skills, then you you're able to get to a point where your agents are able to not just verify that the

14:28

14 minutes, 28 seconds

work that they're doing is correct, but that it's also high quality. And again, because of verification, you can collect

14:37

14 minutes, 37 seconds

real performance metrics. you can get real numbers and statistics and telemetry on uh the like performance of the application.

14:49

14 minutes, 49 seconds

Um so I think that's a really important part to invest in. Um another thing I think is really

14:57

14 minutes, 57 seconds

important is refactoring and rewriting your architecture to be more agent friendly. Um, and I almost want to say

15:06

15 minutes, 6 seconds

that uh this is one of the most important things you can do um as a as a software engineering team because um if

15:14

15 minutes, 14 seconds

you really truly believe that agents are going to be writing all the code in the future, then we need to design our code

15:21

15 minutes, 21 seconds

bases so that they do the right thing by default. And you'll find that there's this uh I almost want to say like a a

15:30

15 minutes, 30 seconds

scale or continuum between uh you know these different pieces of building trust in your agents where um

### Chapter 4: Architecting for agents

15:39

15 minutes, 39 seconds

on you know I have like five of these points here where uh the code base is really like the best

15:48

15 minutes, 48 seconds

form of memory because agents love to extend existing patterns that they see.

15:54

15 minutes, 54 seconds

Um, and you know, uh, I think this is just the nature of how LLMs work where, uh, they're more likely to use whatever

16:03

16 minutes, 3 seconds

it is in their context window, um, to make changes. And of course, the files that the agents read and opens are part

16:13

16 minutes, 13 seconds

of its context window. Um, and therefore the code base is a really important part of uh because you know agents aren't

16:21

16 minutes, 21 seconds

going to just refactor your code every single in every single PR. They're going to just look at what's already there and just extend. The next level I think is

16:30

16 minutes, 30 seconds

about static analysis where you have llinters, you have compiler diagnostics,

16:36

16 minutes, 36 seconds

you have uh continuous integration. Um and these are guidelines and constraints that you can

16:45

16 minutes, 45 seconds

enforce in your codebase so that whenever you correct your agent, you find that you know they just keep making the same mistake.

16:54

16 minutes, 54 seconds

um you can add those as lint rules or even better you can refactor your codebase so that the mistake that the agent is making becomes categorically impossible.

17:05

17 minutes, 5 seconds

Um and then a step above that right where uh where and this is where we're starting to get more into uh less of like a hard constraint and

17:14

17 minutes, 14 seconds

enforcement and more into the realm of guidance. You have things like rules, you have bugbot, you have skills um

17:22

17 minutes, 22 seconds

which you know your agents will obviously sometimes and mostly use uh when they're doing their work, but there's also a chance that it might for

17:31

17 minutes, 31 seconds

various reasons you know forget to read a rule or maybe the user that is piloting the agent ignores them. Uh so

17:40

17 minutes, 40 seconds

these aren't quite as enforceable but also an important part of um setting up your environment so that you

17:49

17 minutes, 49 seconds

can really trust what your agents are doing.

17:52

17 minutes, 52 seconds

Uh and then finally you have the style guide which is really only enforceable by humans in a code review. I guess you could put the put these in your rules

18:01

18 minutes, 1 second

and and bug bot and skills as well. But if you don't then you have this big glaring hole in your uh review process

18:10

18 minutes, 10 seconds

where now humans have to you know look at every single line that's being changed and remember to comment and with

18:18

18 minutes, 18 seconds

the rate of pull requests that are coming in it just it just becomes impossible. So I definitely wouldn't recommend you know relying only on the

18:26

18 minutes, 26 seconds

style guide. I think the style guide or you know like looking at human reviews is a good place to start um in terms of

18:34

18 minutes, 34 seconds

what's missing but you should really invest the time to think about the other four parts uh you know your codebase

18:42

18 minutes, 42 seconds

making things categorically impossible through better data structures or algorithms um static analysis and then of course

18:51

18 minutes, 51 seconds

you layer that with rules and bug bot and skills Um on the codebase front uh

19:02

19 minutes, 2 seconds

and in the Grockbot codebase we actually've invested into send setting something up that we call Dune which is

19:10

19 minutes, 10 seconds

our agent friendly framework. So um the inspiration for Dune really came about from a lot of performance issues we're

19:18

19 minutes, 18 seconds

seeing we were seeing in uh the cursor agent window and so a lot of lessons

19:24

19 minutes, 24 seconds

came out of that exploration but um the key principle that we landed on is

19:31

19 minutes, 31 seconds

really that agents love taking shortcuts.

19:36

19 minutes, 36 seconds

So what if we designed a framework such that the shortcut you know the easy path is the right path for agents and also

19:45

19 minutes, 45 seconds

one that would be a codebase that is you know maybe pretty annoying for humans to work in uh because it's so locked down

19:53

19 minutes, 53 seconds

in terms of what you can do and what you can't do. But uh it actually creates the perfect environment for agents especially ones that have very minimal

20:02

20 minutes, 2 seconds

context because you know not every contributor to your codebase is going to be an engineer anymore. You can have designers, you can have product product

20:10

20 minutes, 10 seconds

managers, you can have CEOs you know going into the codebase and and shipping features. So we want to really think a

20:18

20 minutes, 18 seconds

lot about how we invest and set up our code bases so that you know even agents that are piloted by busy people with not

20:27

20 minutes, 27 seconds

a lot of context can do a good job by default.

20:31

20 minutes, 31 seconds

And like I mentioned before um your code base is really a form of memory for agents because they love to extend the

20:40

20 minutes, 40 seconds

existing patterns that they see. And the reverse is actually also true, right?

20:46

20 minutes, 46 seconds

You can invest the time to set up your codebase um in a way that things are, you know, bad patterns are categorically

20:53

20 minutes, 53 seconds

impossible or you have like lint rules that prevent them. But the reverse is also true in the sense that um if you

21:01

21 minutes, 1 second

have existing anti-atterns, you'll actually find that these will spread kind of like a virus. um where you have

21:10

21 minutes, 10 seconds

like one small workaround or a comment that explains a workaround and you'll quickly find that agents just

21:18

21 minutes, 18 seconds

love to copy that and then in a matter of a few days or a few weeks you'll find that the workound has spread everywhere

21:26

21 minutes, 26 seconds

and it's now becomes it has become like a de facto pattern for all agents and that's a really really bad place to be

21:34

21 minutes, 34 seconds

to be in and that goes back to what I was saying about why it's really important And you know whenever you're correcting your your agents that you

### Chapter 5: Dune framework principles

21:42

21 minutes, 42 seconds

invest the time into thinking about codebased changes and static analysis to and and of course the layering them with

21:51

21 minutes, 51 seconds

rules good rules and bugbot and skills uh because of of that reason.

21:58

21 minutes, 58 seconds

Um, and another analogy that I like in addition to the Michelin kitchen is this idea that, you know, your code base is

22:06

22 minutes, 6 seconds

kind of like a garden where you have uh workarounds uh, you know, that seem seemingly that seem kind of innocent at

22:15

22 minutes, 15 seconds

first, but then because of the nature of agency, you just copy that pattern over and over again and you quickly end up

22:21

22 minutes, 21 seconds

with a very, you know, vibecoded codebase that is, you know, a pain in the butt. to maintain and has a lot of

22:31

22 minutes, 31 seconds

performance issues. So in my opinion, the perfect agent codebase is one that's so locked down that you know it's again

22:39

22 minutes, 39 seconds

it's like really annoying for humans to to write code in but it's so conventional it's so standardized that

22:48

22 minutes, 48 seconds

uh you know even innocent looking patterns are just forbidden. Um, and the best example of this I have is actually

22:56

22 minutes, 56 seconds

something that seems very very innocent when you look at it, but when you think about it, it's actually really bad. And

23:03

23 minutes, 3 seconds

that pattern is uh agents leaving comments in the code. Now, you know, when I first saw agents starting to do

23:11

23 minutes, 11 seconds

this, I initially wasn't well, I I did think that a lot of them were slob, but I also thought that, you know, it

23:19

23 minutes, 19 seconds

actually doesn't it's it's not a bad thing, right? I guess if agents are leaving comments in the code because as humans we left comments in the code

23:27

23 minutes, 27 seconds

whenever we saw you know edge cases or we needed to actually make a workaround or you know leave a note to ourselves or

23:36

23 minutes, 36 seconds

a colleague on a particularly tricky part of the codebase.

23:41

23 minutes, 41 seconds

But what I quickly realized when we saw this happening in the cursor codebase was that agents were just using the

23:49

23 minutes, 49 seconds

comments uh around the code as justification for why it wasn't going to solve the actual problem and instead

23:58

23 minutes, 58 seconds

paper over it with a band-aid or a short-term solution.

24:04

24 minutes, 4 seconds

So in Dune, which is again the framework that powers Grothbot, we made the choice

24:10

24 minutes, 10 seconds

to um we made the choice to actually ban comments for that reason where so that

24:18

24 minutes, 18 seconds

agents would not just copy that pattern and uh you know propagate it everywhere in the codebase.

24:28

24 minutes, 28 seconds

So uh my pitch here is that every team really needs something that you know a role that I'm calling a gardener. Um in

24:38

24 minutes, 38 seconds

the same way that uh you know with a real garden you need someone who is thinking a lot about the uh you know

24:46

24 minutes, 46 seconds

things that can kind of creep in and grow in ways that you don't want. like you know you have weeds, you have uh you know just other types of organic growth.

24:58

24 minutes, 58 seconds

I don't really know gardening that well.

25:00

25 minutes

Um but you have things that you know unwanted pests and and stuff like that that kind of creep in in your codebased

25:07

25 minutes, 7 seconds

and so you want to nip them in the bud as soon as possible before they start propagating everywhere.

25:14

25 minutes, 14 seconds

Um a lot of the principles behind Dune are really centered around these three things.

25:20

25 minutes, 20 seconds

First of all, we want to delete tech depth that we already have for, you know, for reasons I just mentioned. We

25:27

25 minutes, 27 seconds

want to keep uh or enforce a single pave path for most blessed patterns.

25:35

25 minutes, 35 seconds

uh you know there should be one conventional way to do some things uh so that agents don't really need to guess and there should be enough guidance in

25:43

25 minutes, 43 seconds

the codebase in CI in lint rules uh so that the agents are

25:49

25 minutes, 49 seconds

guided to do to to follow that path and finally whenever you see tech or bad

25:57

25 minutes, 57 seconds

patterns your instinct should be I need to write a lint rule against it you don't always have to clean it up immediately uh because if you write a

26:05

26 minutes, 5 seconds

lint rule, you can at least stop the bleeding uh and which you know doesn't solve the problem entirely but it at least prevents it from growing. Um, so I

26:14

26 minutes, 14 seconds

definitely recommend, you know, really thinking a lot about how you can guard against anti-atterns so that they don't

26:22

26 minutes, 22 seconds

uh spread like a virus. And then also spend time to actually, you know, get your agents to clean them up so that

26:30

26 minutes, 30 seconds

your codebase is just constantly kept in a state where you would be happy if an agent were to copy it. That's the kind

26:38

26 minutes, 38 seconds

of mindset that I would recommend having.

26:42

26 minutes, 42 seconds

Uh and then I won't actually go through all the details of Dune itself. Uh but I'll just kind of gloss through some interesting parts. Um so again as a

26:50

26 minutes, 50 seconds

reminder Dune is the architecture the client framework that we built to power grabbot.

26:56

26 minutes, 56 seconds

We've invested a lot into you know all the things I was saying where we have conventions. We have a lot of conventions about where code should live

27:05

27 minutes, 5 seconds

and um where and how uh code should be imported between them. So in Dune

27:12

27 minutes, 12 seconds

applications you know there's different concepts where like for example features are all coll-located in a single folder

27:19

27 minutes, 19 seconds

um you have an entry point um that's you know in the react part of the code that determines or you can kind of think of

27:26

27 minutes, 26 seconds

it like a route uh you have transcript cards that show up in the graphbot application you have a host that runs on

27:34

27 minutes, 34 seconds

the you know the graphbot virtual machine and then of course you have your client uh which uh powers as far as the

27:42

27 minutes, 42 seconds

uh overall gene application. And we have a lot of um strict boundaries between

27:49

27 minutes, 49 seconds

these things where um just an as an example, things that run on the main process uh or the main thread in

27:58

27 minutes, 58 seconds

Electron aren't allowed to be run on the renderer thread. And we keep that separation very intentionally because uh

28:05

28 minutes, 5 seconds

of lessons we learned from cursors agent window where we would sometimes see code

28:12

28 minutes, 12 seconds

accidentally uh get imported into the renderer thread and you know slow code and uh since uh on the renderer thread

28:21

28 minutes, 21 seconds

you want your UI to be very smooth and uh performant uh you need to make sure that you don't have any long tasks or

28:30

28 minutes, 30 seconds

you know things that take longer than 16 milliseconds for if you want like 60 frames per second or 8 milliseconds if

28:38

28 minutes, 38 seconds

you want 120 frames per second. And so your renderer has to be constantly in a

28:44

28 minutes, 44 seconds

state where uh it is uh you can really kind of chunk up the work um and not do them all at once.

28:53

28 minutes, 53 seconds

Um and so we have code within Dune that enforces this these boundaries through

28:59

28 minutes, 59 seconds

the import uh and dependency graph. Uh but yeah, that's just an example of a pattern that we saw lead to really bad

29:07

29 minutes, 7 seconds

performance that we um categorically eliminated through uh the architecture of the of Dune.

29:17

29 minutes, 17 seconds

Um and then all of these other pieces aren't that interesting. Uh but again

### Chapter 6: The gardener role

### Chapter 7: Codebase as memory

29:24

29 minutes, 24 seconds

the the core theme here you know it's not about Dune but the idea that um an

29:32

29 minutes, 32 seconds

agent friendly framework of your own is actually very very powerful and it can encode all of the learnings that you and

29:40

29 minutes, 40 seconds

your you know your best engineers on your team have tribal knowledge of. Um and um I think the lesson here is that

29:48

29 minutes, 48 seconds

how do you take that away from you know what used to be in the style guide process of reviewing code and you know

29:57

29 minutes, 57 seconds

engineers reviewing other engineers work and leaving comments um to extract almost like extracting

30:05

30 minutes, 5 seconds

that knowledge and encoding that into the framework into the codebase itself so that the codebase access the memory

30:13

30 minutes, 13 seconds

right it's the the thing I keep coming back to this idea that you know the codebase is just the thing that it's the

30:20

30 minutes, 20 seconds

the materialized snapshot of the state in which you want your agents to extend and you want that code base to be so

30:28

30 minutes, 28 seconds

pristine so great that the next agent that comes along is just very likely to continue that pattern and keep it really really good.

### Chapter 8: Automating workflows

30:38

30 minutes, 38 seconds

Um, and if you spend enough time on this process, uh, like I mentioned, you can really set up, uh, a Michelin kitchen or

30:46

30 minutes, 46 seconds

a software factory where, um, because you spent so much time on,

30:54

30 minutes, 54 seconds

you know, all of these pieces that allow you to trust your agents, whether it's in the codebase, whether it's lint

31:00

31 minutes

rules, um, whether it is, uh, you know, diagnostics or rules or

31:06

31 minutes, 6 seconds

bug bar or skills. These layers come together um and provide you a lot of

31:13

31 minutes, 13 seconds

trust because now you know just imagine for a moment you're working in Rockbot codebase. Um

31:21

31 minutes, 21 seconds

it's super locked down. You know it's like almost impossible to write bad code. So you know you can even an agent

31:27

31 minutes, 27 seconds

with very little context. uh you know even a agent with not a lot of reasoning can come in and and actually write code

31:35

31 minutes, 35 seconds

that's good and going back to my example about the Michelin factory I think there's a lot here right where you know

31:43

31 minutes, 43 seconds

we're setting up our agents our bots with skills and tools you know we're training them uh we're setting up our

31:51

31 minutes, 51 seconds

kitchen in a way that makes sense right for the agents and bots to do the right thing by default uh uh you know whenever

32:00

32 minutes

we see for example in in a kitchen example if we notice that uh one of our cooks or dishwashers is constantly

32:07

32 minutes, 7 seconds

tripping over something of course we need to fix that right we need to problem solve and ensure that you know others don't trip as well because you

32:14

32 minutes, 14 seconds

know in a kitchen it's a very dangerous place and you don't want to hurt yourself it's the same mindset I think that we should have with

32:22

32 minutes, 22 seconds

our code bases how do we set it up so that even agents uh without a lot of uh

32:30

32 minutes, 30 seconds

knowledge can and do a good job. Um, and I think with uh, you know, Grockbot,

32:38

32 minutes, 38 seconds

Grockbot and cursor play an interesting role together where Grockbot is really great at um, providing what I call the

32:46

32 minutes, 46 seconds

outer loop because you can connect Grabbot to lots of different uh, you know, different connectors like Slack to

32:54

32 minutes, 54 seconds

Data Dog, Sentry, uh, Planet Scale, whatever services that you use and you can aggregate all of that information together and use that

33:02

33 minutes, 2 seconds

to really good decisions for itself. Uh some people call this like a company brain. Uh I don't really think I

33:11

33 minutes, 11 seconds

personally don't think you need anything that sophisticated here because agents are really good at using tools. And so

33:18

33 minutes, 18 seconds

if you connect these tools to Grockbot um and you start having your Grock bots

33:25

33 minutes, 25 seconds

auto kick off things like cloud agents, you can actually find that it's really not uh you don't really have to invest

33:34

33 minutes, 34 seconds

in a lot of infrastructure to build a software factory. Um in fact, I'm gonna, you know, cross cross out this this term

33:42

33 minutes, 42 seconds

because I don't like this term. Um, uh, I think you can set up this personal Michelin Kitchen for yourself through

33:50

33 minutes, 50 seconds

Grobot, things like Grockbot routines, which let you subscribe to, you know, Slack threads to sentry alerts that let you kick off things automatically.

34:02

34 minutes, 2 seconds

And when you combine all of these things that I've been mentioning, you know, your codebase, your rules, your skills,

34:08

34 minutes, 8 seconds

uh they all compound and Grockbot uh will be able to, you know, automatically

34:15

34 minutes, 15 seconds

respond to events that come from the outer loop and then kick off cloud agents. Um, and you can also set up

34:23

34 minutes, 23 seconds

cursor automations and use our SDK uh to set up um bot additional bots as well

34:30

34 minutes, 30 seconds

that reuse a lot of these pieces of agent infra that you've set up um and allow them to do much more complicated tasks.

34:41

34 minutes, 41 seconds

So if you if you if you've done all this then I think you can get to a point where uh you know uh I have some screenshots here of some of our

### Chapter 9: Achieving a high-trust environment

34:50

34 minutes, 50 seconds

automations and our agents in uh that that work on cursor where we are automatically

34:59

34 minutes, 59 seconds

reproducing bug reports. We're automatically opening pull requests. we are um essentially adding a lot of value

35:08

35 minutes, 8 seconds

to the entire team uh because all of these things compound.

35:15

35 minutes, 15 seconds

So if we kind of zoom out again um and go back to this graph,

35:24

35 minutes, 24 seconds

I think that to kind of close off the talk, um if you spend a lot of time thinking about all of the pieces that

35:31

35 minutes, 31 seconds

you need uh to be able to ascend the trust graph, uh you start getting to a place where you can uh really trust your

35:40

35 minutes, 40 seconds

agents more and parallelize your work and also empower your entire team to build on top of these uh pieces of

35:49

35 minutes, 49 seconds

infrastructure for your agents um and empower everyone, you know, every engineer on your team, every builder to

35:57

35 minutes, 57 seconds

be extremely productive and be able to write high quality code. So, the last thing I want to leave you with is actually this piece.

36:06

36 minutes, 6 seconds

Uh sorry, not that piece, but this piece. Um I think if there's only one thing you take away from my talk, it should be this this slide here. uh which

36:15

36 minutes, 15 seconds

is you know these are the activities that will help you build up towards a high trust environment. You know,

36:23

36 minutes, 23 seconds

whenever you find yourself correcting and intervening your agent, um you really want to think about it from these

36:30

36 minutes, 30 seconds

five pieces and where is the most effective step in this um sequence uh in

36:39

36 minutes, 39 seconds

order to uh get make your agent you know much more trustworthy. Um and of course I definitely recommend thinking about

36:48

36 minutes, 48 seconds

thinking about it in this order where you know you uh either invest the time to make that pattern uh categorically

36:56

36 minutes, 56 seconds

impossible through your codebase and architecture and data structures or you start looking at things like static analysis and then you layer that on with rules and bugbot and skills.

37:09

37 minutes, 9 seconds

If you do all of that and you also spend some time, you know, thinking about uh your code quality uh in in terms of of

37:17

37 minutes, 17 seconds

skills, you get to a place where you trust the you trust the environment so

37:24

37 minutes, 24 seconds

much that your agents can just be free, right? And uh personally, I have spent a

37:31

37 minutes, 31 seconds

lot of time for this for Grockbots codebase for example and uh this is really the secret, right? Well, it's not really a secret. It's it's a lot of hard

37:40

37 minutes, 40 seconds

work. But um I hope you found this talk useful and uh please reach out to me on X. Uh my my handle is potato with an E.

37:50

37 minutes, 50 seconds

Um and uh I hope that you'll have a lot of fun and success pulling your own Michelin Kitchen. Thanks for watching.