
ref: [mattpocock/skills: A complete AI Coding workflow, end-to-end](https://www.youtube.com/watch?v=M6mYodf0dJM)

0:00

Hello friends. It occurs to me that I've

0:01

never actually put together a proper

0:04

tutorial for my skills repo. At the time

0:06

of recording, this repo is up to 162,000

0:09

stars. We have 7.5 million downloads,

0:12

and I've never made a tutorial for it. I

0:14

get questions all the time like, "What

0:15

is the sequence I should use these

0:17

skills in? How should I install them?

0:18

How should I set them up?" So, this

0:19

video is going to be a walkthrough of

0:21

the main flow you use when you're using

0:24

these skills. We're not going to look at

0:25

the advanced stuff. We're not going to

0:26

look at the new stuff really. We're just

0:29

going to focus on the main flow, the

0:31

stuff you need to get started. To walk

0:32

you through this, I'm going to be using

0:34

one of my work repos, which is the AI

0:36

Hero CLI. This is the command line

0:38

interface that drives a lot of my uh

0:40

exercises that I use on my courses. I've

0:42

never actually set up my skills to work

0:44

with this repo, so now is a great

0:45

chance. If you want to set up my skills

0:47

on a brand new project, you just do

0:48

this, except you do it in an empty

0:50

directory. So, it works the same whether

0:51

you're using a brownfield codebase or a

0:53

greenfield codebase. I'm going to open

## Installing the skills repo

0:54

up the command line interface here and

0:57

I'm going to type npx skills at latest

1:01

add mapco/skills.

1:03

This assumes a couple of things. It

1:05

assumes that you've got NodeJS

1:07

installed. This npx comes from NodeJS

1:10

and it runs the skills.sh command line

1:13

installer from Versel. What this

1:15

basically does is it installs a GitHub

1:18

repo of skills called map pog skills and

1:20

it can walk through a few uh setup

1:22

questions here. It first says it needs

1:24

to install the following packages. Yes,

1:25

that seems fine to me. And then it did a

1:28

couple of things and we now have a long

1:30

list of all the skills that we could

1:32

install. It found 38 skills here, which

1:34

is a lot. And you can see if I scroll up

1:36

and down, they're in two groups. We've

1:38

got the Matt PCO skills and then we've

1:40

got other skills. So, the Matt PCO

1:43

skills are the ones that I have blessed

1:45

as the skills that I think are good

1:46

enough to be public facing. The other

1:48

ones are ones that I'm experimenting

1:50

with right now and may delete in future.

1:53

What I recommend you do is you go to the

1:54

top here and you can kind of go up and

1:56

down. It's kind of broken, I have to

1:59

say. And if you press space here, and

2:01

you should see that if you scroll up,

2:03

okay, they're now all selected. You

2:05

press space, and then you press return,

2:08

and now uh you've selected all of the

2:10

official skills. I'm not terribly happy

2:12

with Versel's CLI here, so I may change

2:14

it in future or maybe even just ship my

2:16

own. But uh for now that's as good as it

2:18

gets. One thing that is good is that it

2:20

will set up your skills to work with any

2:22

agent. So I use claude code, but you can

2:25

go down here and sort of just select the

2:27

ones that you want. I'm using space to

2:29

select. I think by default if I zoom out

2:32

a touch then it supports all of these

2:35

universal ones up here. So cursor,

2:37

codeex, client, etc. But anything that

2:40

uses like clawude skills such as claude

2:42

code then you need to set up yourself.

2:44

So, I'm going to press return here, and

2:46

it should now be configured to set up my

2:48

skills for claw code. The installation

2:50

scope defines where your skills are

2:51

installed, whether they're installed

2:53

just in the current directory or whether

2:54

they're global. This will depend on what

2:56

your team's conventions are. If you're

2:58

working in a team, I would say that

2:59

project skills are the right way to go.

3:01

That way, everyone is using the same

3:03

skill set on every project, and it means

3:05

that you can contribute to the skills

3:07

together and make those decisions

3:08

together. But global is fine if you're

3:11

just a solo developer working on your

3:12

own stuff like I am. So I'm going to

3:14

press return here. Install it in my home

3:16

directory. And I'm going to choose sim

3:18

link as the recommended way. The choice

3:20

here is whether you copy it to the

3:22

agents folder as well as the uh claude

3:25

folder. And it's kind of not a nice way

3:28

to do it. Sim link is just the nice easy

3:30

way to do it. So I wouldn't even make a

3:31

decision here. Just choose sim link. So

3:33

it now gives you a summary of all the

3:34

things that you're installing here.

3:36

There seems to be an alert on socket

3:38

about to spec. I'll take a look at that

3:39

later. But yes, we can proceed with

3:41

installation. And it's now installed all

3:43

of the skills. This means then that I

3:45

can run Claude inside here or whatever

3:47

your agent is. And I'm going to create a

3:50

new. So I'm just going to say hello to

3:52

get out of this agents view here. Now

3:54

depending on the harness you're using,

3:55

this will show up in different ways. But

3:57

on Claude Code, I can press forward

3:59

slash. And I now see that I have a few

4:01

skills available to me. I have grill me,

4:03

grilling, wfinder, grill with docks,

4:06

etc. Loads of stuff. Now the difference

4:07

between my skills and lots of other

4:09

skills repos that are out there is my

4:11

skills are mostly user invoked. That

4:14

means that if I run context here lot not

4:18

many of my skills actually leech their

4:20

way into the description and the

4:22

descriptions I have are quite short and

4:24

precise. So that means that even though

4:26

we've downloaded all of my skills, the

4:28

skills only take up 660 tokens here. So

4:32

very very light in terms of context

## Running setup and configuration

4:34

load. So okay, we got the skills. Now

4:36

what we have to do is we have to run

4:38

setup map poclls and this will do a few

4:41

things. My skills rely on some uh

4:44

configuration inside the repository and

4:47

this does a few things for you. The

4:49

first thing is it means you need to use

4:52

an issue tracker. We're going to be

4:54

saving um specs. We're going to be

4:56

saving tickets and we need to save them

4:58

somewhere. You've got kind of an

5:00

infinity of choices here. You can use

5:02

GitHub, you can use local markdown, or

5:04

you can literally use anything. The way

5:06

that the skill works is that it looks at

5:09

your local configuration. And so you can

5:11

set it up for Jira, you can set it up

5:13

for linear. And the way you do that is

5:14

you just tell the agent what you want to

5:16

set it up for, and it will go and set it

5:18

up for it. I just want to emphasize that

5:19

people ask me all the time, how do I

5:21

make my skills work with Jira, work with

5:23

beads, work with linear? It already

5:26

does. All you need to do is just run

5:27

setup map pco and just say set it up

5:30

with Jira. Except I don't want to set it

5:32

up with Jira. I'm just going to set it

5:33

up with local markdown please. So that's

5:36

fine by me. The next question to answer

5:38

here is about triage labels. So there

5:40

are a set of labels that the skill

5:41

relies on to communicate information

5:43

about the tickets that it produces. It's

5:45

not really that important here. So I'm

5:47

just going to accept the defaults. You

5:49

can look at the docs on the triage skill

5:51

if you want to learn more. So defaults

5:53

is fine. The next one is about the

5:55

domain documentation. So my skills like

5:58

to have a little bit of docs, a

6:00

context.md

6:02

file and an ADR inside the repo. And

6:05

it's basically asking if it's going to

6:07

be a single context or a multicontext. I

6:09

think single context is the way to go

6:12

here. Multicontext is if you have a big

6:14

monor repo and you need lots of

6:16

different uh bounded contexts within it.

6:19

But for 99% of people, single context is

6:22

going to be fine. All right. So it's

6:23

gone ahead and written a few things

6:25

here. The first thing it's written is

6:27

inside clawude.mmd. It's added a few

6:30

little links here. So this is the new

6:31

stuff. It's just linking to the issue

6:34

tracker docs, linking to the triage

6:36

labels and linking to the domain docs.

6:38

And each of these are at uh docs agents

6:42

domain issue tracker. So we can see here

6:44

that it's going to save all of the

6:46

issues and specs inside a scratch file.

6:49

So with that, our setup for this repo is

## Getting started with Ask Matt

6:52

complete. And so you might be thinking,

6:53

how do I get started? Well, before we

6:55

get started, I'm going to show you one

6:57

more really cool thing. You can, if

6:59

you're following along, just stop the

7:00

video now and use one skill. You can use

7:03

the ask Matt skill. This ask Matt skill

7:05

is essentially me as a skill. It knows

7:08

everything that is needed about the

7:10

skills repo and what you should do

7:12

first. So we can say, ask Matt, how do I

7:15

get started? I want to make some code

7:16

changes here. What is the main flow I

7:18

should use? I can now submit that and

7:20

see what it says. By the way, I'm using

7:22

Whisper Flow as my transcription. So,

7:23

here we go. It's saying the main flow

7:25

idea to ship. Since you have a codebase,

7:27

start at the top of the main flow and

7:29

walk down in it in one unbroken context

7:32

window. So, it's very um kind of really

7:36

telling you how to use your sessions as

7:39

well. I really believe that being

7:41

conscious about the context window that

7:43

you're using, the tokens that you're

7:45

using is essential to using AI. Well, it

7:47

says you should start with grill with

7:49

docs. It interviews you to sharpen the

7:51

idea and because you're in a repo, it's

7:52

stateful. It records what it learns in

7:55

context.md and ADRs. This is where you

7:57

turn I want to change X into a crisp

7:59

defensible plan. Defensible is such an

8:01

LLM phrase. Honestly, can you settle

8:03

every open question just by talking? If

8:05

a question needs a runnable answer, then

8:07

you can use prototype, which I've done a

8:09

video about on it. Bridged in and out of

8:11

by handoff. If not, skip this. Once

8:13

you've done the interviewing grill with

8:15

docs, you can either go straight to the

8:17

implement skill or if it needs multiple

8:19

sessions to go through, then you can go

8:21

to to spec and to tickets. Let me make

## Main workflow explained

8:24

this a little bit clearer for you. The

8:25

default flow looks like this. You start

8:27

with grill with docs and this interviews

8:30

you based on the idea that you want to

## Grill with docs interview session

8:31

produce. For instance, if I clear out of

8:33

ask Matt, uh, of course, I could go and

8:35

ask follow-ups here, use it as a

8:36

tutorial itself, but let me just show

8:38

you. I'm going to say grill with docs.

8:40

And I'm going to kick it off with an

8:41

idea. I'm going to say I would like to

8:44

remove most of the internal tooling on

8:46

this CLI to make it just only public

8:49

facing. There's a lot of croft here. I

8:51

want to just take this repo down a

8:53

notch. It really can be as vague as

8:55

this. You don't need to do too much

8:56

here. Grill with Docs is going to do the

8:58

heavy lifting by asking you a bunch of

9:00

follow-up questions. It's going and

9:01

exploring a bunch of code here. And by

9:03

the way, [clears throat] I'm using

9:04

Claude Code. I'm using Opus 4.8 on

9:06

medium effort. But you really don't have

9:09

to use the same setup as me. these

9:10

skills are being used by a bunch of

9:12

different people, bunch of different

9:13

harnesses, different models, different

9:15

effort levels. And we can see it's

9:16

already asked the first question here.

9:18

So, it's gotten a clear map of the

9:20

entire repo. It's looking at the

9:21

internal namespace with 11 subcomands.

9:23

So, this is what a grilling session

9:25

looks like. You go through all of the

9:27

questions until you feel or you and the

9:30

agent feel that you've reached a shared

9:32

understanding. I'm going to do that now

9:33

and then I'll check in with you once I'm

9:35

done. Okay, it didn't end up taking too

9:38

long. We ended up with what, six

9:41

questions. That's not very much for a

9:42

grilling session. Usually mine end up

9:44

being about sort of 20 questions

9:45

depending on the size of it. But we've

9:47

ended up with a decent plan. We're going

9:49

to delete uh 10 command files, delete

9:52

three tests, rewire shared modules. And

9:54

all I did here was I just answered

9:56

questions until it said, "Okay, we've

9:59

walked the whole tree. We've reached a

10:00

shared understanding. Let me lay out the

10:03

plan." Notice here I wasn't using plan

10:05

mode for this. I was actually in auto

10:06

mode in claw code which is kind of like

## Creating specs and tickets

10:08

the default mode and you now have a fork

10:10

in the road. If you think that this work

10:13

is going to be big enough that it will

10:15

need multiple agent sessions then you

10:17

can skip numbers two and three here and

10:20

go straight into implement. The way you

10:22

would do that is you would just say uh

10:24

forward slashimplement this. And in this

10:27

case I do think that is what we should

10:29

do. I've still got about um I think of

10:32

my context window as kind of like ending

10:34

or getting significantly dumber at

10:36

around the 140k mark. I think of that as

10:40

kind of like the smart zone of the LLM.

10:42

If you go above 140K, you end up sort of

10:44

with, you know, attention degradation.

10:46

It ends up getting stupider, does weird

10:48

hallucinations. So, I think of having

10:50

like, okay, we've got 100K of budget

10:52

here to remove 10 commands. That seems

10:55

super easy. Definitely something, you

10:57

know, we can definitely do that. So this

10:58

is what I would usually do. I would just

10:59

say implement and then I would leave it,

11:01

let it run and it would finish the work.

11:03

However, in the interest of showing you

11:05

everything, I'm going to pretend that

11:06

this work is going to take more than one

11:08

session that I've maybe run out of

11:10

context window in the current or run out

11:12

of smart zone in the current window and

11:14

I'm going to need to spread this out

11:16

over multiple context windows. So I'm

11:18

going to call to spec here instead. So

11:20

instead of writing implement this, I'm

11:22

going to say to spec here and that's it.

11:25

What this is going to do is it's going

11:26

to take all of the discussion that I've

11:28

had, all of this 46.1K tokens, and it's

11:31

going to compress it into a document

11:33

that we can use later. This is where our

11:36

issue tracker comes in. So, this issue

11:38

tracker, we're just going to use local

11:39

markdown files. And so, it's just going

11:41

to spit out the spec into a local

11:42

directory. This spec is going to be the

11:44

destination that we're heading to over

11:47

this multi- sprint. In other words, this

11:50

is what we're going to end up with. This

11:51

is the description of everything of how

11:53

it's going to look at the end. And then

11:54

the tickets is the description of how

11:56

we're going to get there. Okay, we can

11:58

see it's been uh written and published

12:00

to the issue tracker. If I open this up,

12:02

we can see it is in here. So, it's very

12:04

nice and detailed. It's got a problem

12:06

statement, a solution, a bunch of user

12:08

stories, implementation decisions,

12:10

testing decisions, a lot of stuff here.

12:13

And this is going to be really useful

12:14

because we'll be able to compare this at

12:16

the end to make sure that our

12:18

implementation matched the spec. So, now

12:20

that we've got the spec, I'm going to go

12:21

into the same session. Not going to

12:23

change sessions here. And now I'm going

12:24

to say two tickets. And this is where it

12:27

will basically try to turn the spec into

12:30

an implementation plan. Each one of

12:32

these tickets is supposed to just be the

12:35

size of a single context window or a

12:37

single smart zone. And if we look here,

12:39

we can see that it's kind of given us

12:42

three tickets here. So three slices. I

12:45

think that these three slices are a

12:47

little bit much. I actually think it can

12:48

be done in one slice. do it in one slice

12:52

instead. And so it's now put this in a

12:55

file. So it's put the ticket in

12:57

tickets.md. Now, this is quite a bad

12:59

example because it's kind of copying the

13:01

stuff that's in our product requirements

13:02

document. So let me show you an actual

13:04

real example. Here is a spec that I

13:06

implemented a couple of days ago to

13:08

remove a bunch of stuff from a repo. So

13:11

I'm on a real removal spree recently.

13:14

And you can see that this is the spec

13:15

and underneath it, it has 11 subissues.

13:19

So 11 tickets underneath it and each of

13:21

these tickets, so this is a very

13:23

detailed spec. Each of these tickets is

13:26

a single context window session. So if

13:28

we click into here, we can see it's just

13:31

pretty short. Most of the acceptance

13:33

criteria is already in the main spec.

13:36

And so this one is just literally what

13:38

do you build in this session. So that's

13:40

number session one, then session two,

13:42

then session three. You can see that how

13:45

this breaks down a huge chunk of work

13:48

into manageable pieces that the agent

13:50

can then go and do. However, here we are

## Implementation and code review

13:52

left with a single manageable piece. So

13:55

what I'm going to do is I'm going to

13:56

clear the context here. Now we have

13:59

everything we need so that we can just

14:01

run a bunch of agents to tackle this

14:03

problem. So I can clear the context and

14:06

then I'm just going to say at tickets

14:08

here and before that I'll say forward

14:11

slashimplement this. So now because we

14:14

have the spec that decides where we're

14:15

going and the tickets that decide how we

14:18

get there. The agent has everything it

14:20

needs and we're ready to implement. Now

14:22

when you're doing this by hand, the idea

14:23

is that you then implement each ticket

14:26

one by one. So you don't say do every

14:28

single ticket. You say okay we go and

14:31

implement then we see if we've hit the

14:32

smart zone. If we haven't maybe we can

14:34

squeeze in one more ticket here. But

14:37

usually I would say you clear in between

14:40

every single ticket. Then once you've

14:42

done all of the implementation, you've

14:43

got your full thing all implemented,

14:46

then you can go and code review and do

14:48

the final check against the spec. We can

14:51

see here it really was a very small

14:52

piece of work actually. It's only 42.7K

14:55

and it's now about to as part of the

14:58

implement run the code review. As part

15:00

of the implement script, it goes and

15:02

runs all the type check, runs the build.

15:04

Um, it's doing even more verification,

15:07

checking AI hero internal help, shows

15:09

only edit commit, and it's gone and

15:10

loaded the code review skill. This

15:13

reviews based on two axes. First, it

15:15

compares the work done against the

15:18

original spec. This is really useful

15:20

when you've done a huge chunk of work

15:22

and the agent might have forgotten

15:24

things in tickets or the tickets might

15:25

have been unspecified. Doing a final

15:27

pass means you actually nail everything.

15:30

And then it also checks against the

15:32

standards documentation that you've got

15:34

in your own repo. In this repo, we don't

15:35

really have any coding standards

15:37

documented anywhere. But if it doesn't

15:39

detect any, then it uses some classic

15:41

ones kind of from Martin Fowler. So it

15:43

looks at code smells, tries to figure

15:45

out if there's any bad stuff. Doing

15:46

these in sub agents is really important

15:48

because if you do it in the main agent,

15:51

it means that the main agent already has

15:53

written the code. And agents are often

15:55

really bad at editing code or improving

15:58

code they've just written because

16:00

they've wrote it. So they just think,

16:02

"Okay, that's fantastic. That's fine."

16:04

Whereas if you spawn some agents, then

16:06

they're going to have a clear context

16:07

window and they're going to do a much

16:08

better job reviewing the code. Okay, we

16:10

can see that uh both came back. So cross

16:14

checked every acceptance criterion

16:16

against the spec. It checked everything

16:18

against the standards. And cool, we're

16:20

good to go. And it's now committed

16:21

against the current branch. Beautiful.

## Workflow recap and newsletter

16:23

So that is our flow complete. We aligned

16:26

before we got started. We created some

16:28

spec and tickets in order to make sure

16:30

it worked over multiple sessions. We

16:32

then implemented it. And the implement

16:33

skill itself used the code review. This

16:36

is the main flow that all of my work

16:38

runs through. And the stuff that isn't

16:39

in the main flow is stuff that I'm

16:41

experimenting with, stuff that I'm

16:42

improving. I'm always trying to get this

16:45

loop faster, better, easier to run. And

16:48

for that, if you're interested in that,

16:50

then you should check out my newsletter

16:51

for these skills. This YouTube channel

16:53

is a great place to be for subscribing

16:54

to understanding more about the skills,

16:56

but really the good stuff is on the

16:58

newsletter. If you want on the day

17:00

updates when I ship new skills, when I

17:01

add updates to um kind of that you need

17:04

to keep updated with, then this is the

17:06

place to be. But thank you so much for

17:07

watching. Hopefully this tutorial gives

17:09

you an idea on how to get set up with

17:11

the skills and what the main flow is

17:13

supposed to be. Thanks for watching.

17:14

Happy skilling and I will see you very