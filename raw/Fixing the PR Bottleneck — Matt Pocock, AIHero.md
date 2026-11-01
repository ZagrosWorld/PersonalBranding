ref: [Fixing the PR Bottleneck — Matt Pocock, AIHero](https://www.youtube.com/watch?v=LlgiOCmFG_w&list=WL&index=11)

0:01

All right, I'm here to talk about fixing

0:04

the PR bottleneck. And this is kind of a

0:08

grand title for trying to fix the thing

0:10

that most organizations struggle with, I

0:12

think, and have kind of historically

0:14

struggled with before AI. You know, we

0:17

have always had huge numbers of PRs just

0:19

laying around that no one's bothered to

0:21

review. And this has now increased

0:23

massively because of the new strains on

0:25

us because of AI imposing all these

0:27

weird constraints. And to do this, I'm

0:30

going to use the rubric of my skills,

0:32

which is you've kind of heard about,

0:34

maybe you've used them. And I have a

0:36

couple of new skills to announce that

0:38

are going to hopefully improve the way

0:40

that you do PRs, improve the way that or

0:42

improve the speed at which you can

0:44

review them and do them. Speed. Now,

0:49

we're being pushed to do more with less

0:53

essentially or more PRs, more work, more

0:56

stuff. And this is kind of the central

0:58

promise of AI that we're going to be

0:59

able to use these agents to scale

1:01

ourselves up to do more work. And this

1:04

has resulted in the software factory,

1:06

probably the biggest buzzword of the

1:07

day. Everyone's talking about software

1:09

factory that I chat to. And I think of a

1:12

software factory as primarily something

1:14

where instead of the human initiating

1:17

all of this work, we're going to pass

1:19

some of that initiation, some of the

1:21

initiation is going to be done by

1:22

agents. And I think of there.

1:50

Maybe from there you have a classifier

1:52

like Jev come in and say, "Okay, let's

1:54

turn that into a fix or turn that into a

1:56

reproduction." Or maybe I ping people

1:58

straight away. And maybe you have other

1:59

things. Maybe you have planet scale

2:01

hooked up. So it gives you query reports

2:03

on the slow queries on your database.

2:05

Maybe that then triggers a different um

2:07

thing of your software factory. All of

2:08

this is not humans triggering it. It's

2:12

uh deterministic code triggering it,

2:14

right? And so these accelerate your

2:16

software factory. They push more code

2:18

through it. But then you need brakes,

2:20

right? If you just have permanent

2:23

acceleration pushing stuff through your

2:25

factory, you're going to end up with a

2:26

slop cannon, right? You're just going to

2:28

end up with a ton of slop crappy PRs

2:30

that you're not going to be able to

2:32

touch or review or even freaking look

2:35

at. So, you need breaks. These are

2:37

mechanisms that slow down, that increase

2:40

quality, that make sure that your

2:42

codebase doesn't turn into a software

2:44

entropy nightmare because code is the

2:46

environment your agent operates in. And

2:49

if you have bad code in your codebase,

2:51

that is going to be more bad code. And

2:54

so I'm going to talk about these three

2:55

breaks in this talk and talk about how

2:58

we can use them to counterintuitively go

3:01

faster. So automated checks, these are

3:05

the deterministic checks in your repo

3:06

that we've had for thousands of years or

3:08

you know since the 50s. Deterministic

3:10

checks where we have linting and tests

3:13

and type checking and code quality

3:15

metrics. All of these things going

3:17

together and they all work the same

3:19

every time. Layered on top of that we

3:22

have automated review. So we have agents

3:24

who look at our code and say okay you

3:27

know these are for the things that the

3:28

tests didn't catch or this is looking at

3:31

the structure of the codebase in general

3:33

and then on top of that the third layer

3:35

the final layer is human review so

3:37

people looking at the PR and these three

3:40

layers form this kind of cake that we

3:42

end up with when we get to human review

3:45

and so more speed of course means more

3:47

PRs and so the goal here is to make

3:50

human review faster by leaning on those

3:52

first two phases.

3:55

And we got to stop the slop. That's the

3:57

first principle here, which is if you

3:59

raise the quality of the code that

4:00

you're shipping, you're going to end up

4:01

doing less human review because it's

4:04

just going to be better work. And so

4:05

you're going to end up needing to uh

4:07

make fewer interventions.

4:09

So automated checks. Now, automated

4:13

checks are cheap. That's the cool thing

4:15

about them is that they don't cost

4:17

tokens like automated review does. They

4:19

don't cost human effort. They just cost

4:21

CPU cycles. So these are for instance

4:23

you know you run your tests on every

4:25

code change. Maybe those tests do incur

4:27

some tokens because let's say um an

4:30

agent uh creates a bug and the tests

4:32

catch it then you need to spend some

4:34

tokens to go and fix it but those are

4:36

tokens pretty well spent in my opinion.

4:38

So checks are cheap. That means you can

4:40

layer on loads and loads and loads of

4:42

them on your repos and you're probably

4:44

not using enough of them or not being

4:46

creative enough with your use.

4:49

But checks can lie.

4:53

Does a green CI mean that the code is

4:54

ready for merge? No, it does not. And so

4:57

we've always needed on top of these

4:58

checks some extra layer to figure out if

5:02

there's anything catastrophically wrong

5:03

with the code before we ship it. And so

5:06

all of the other phases, the human

5:08

review and automated review, these are

5:10

lie detectors. These are for finding

5:12

lies in the automated checks. Now I want

5:15

to show you some of these lies first of

5:16

all because this helps when we're

5:18

thinking about code and thinking about

5:19

automated checks to see how bad it is

5:22

and how bad things can get. The first is

5:25

tortological tests. A test that just

5:28

reasserts the implementation. Opus 5 got

5:30

addicted to these. I don't quite

5:32

understand why it would have for

5:33

instance x post character limit equals

5:36

280. Can anyone guess the test that was

5:39

written to test this behavior? Right?

5:41

You've probably seen this a thousand

5:42

times. This is real code from agents or

5:45

from stuff that I found my agents doing.

5:47

It said expect x post character limit to

5:49

be 280.

5:51

So the implementation looked like that

5:54

and the test essentially reasserted the

5:56

implementation. That is a tortological

5:58

test and tortological tests are bad

6:02

because they're extremely structure

6:04

sensitive. They're very sensitive to the

6:07

actual internal workings of the system.

6:09

So it means I cannot change that

6:11

constant without a test failing but I

6:15

cannot rename that constant without a

6:17

test failing like I have to do is so

6:19

tied into the structure of my system.

6:21

And I found another one which is even

6:24

more egregious. I would say this is

6:26

incredible uh test. What it's doing here

6:30

is it's essentially testing whether two

6:33

things in the UI appear in the right

6:34

order. So it's checking that the pitch

6:36

detail page uh or rather the video

6:39

section comes after the content plan.

6:41

What it does is it doesn't render it to

6:43

a screen. It just reads the actual file

6:47

the module into its own memory and then

6:50

it's finds the right thing. So finds

6:53

content plan, finds videos, and then it

6:55

expects the videos to be after it in the

6:58

source material, which is crazy if you

7:01

think about it because I can just like

7:02

change the way the source material looks

7:04

and this test will fail. It's too

7:06

sensitive to the structure of my

7:08

codebase. So that's another way that

7:10

automated checks can fail. And there are

7:12

also or sorry, automated checks can lie.

7:16

There are also tests that literally

7:17

cannot fail. And this will feel familiar

7:20

to you if you've abused mocking in the

7:22

past or abused various things. For

7:24

instance, here we have a use audio boost

7:27

function. And this use audio boost

7:29

function uh its internals use the audio

7:32

context API in the DOM. Don't worry if

7:35

you don't know any of this, but what

7:36

we're doing here is we're just stubbing

7:38

it out with some fake methods. And it

7:41

turns out the audio context has some

7:42

complicated error modes and it will fail

7:45

if you use it under strange conditions.

7:47

And so just doing this means our tests

7:49

cannot fail using those modes and we're

7:51

going to hit strange errors in

7:52

production that our tests can't fix. And

7:55

so the question is then if you can cheat

7:59

on automated checks if you know and even

8:02

in good faith ways as well. The the AI

8:05

isn't trying to write bad tests here.

8:08

It's just taking our instructions and

8:10

writing tests that are too tied into the

8:12

structure instead of actually executing

8:14

code. So how do we make automated checks

8:17

harder to cheat? If we can do that then

8:19

we can increase the quality of those

8:21

checks which means which increases our

8:23

quality bar.

8:25

And the first thing I really like about

8:27

this is codebased design. So you can

8:29

actually design your way out of these

8:32

bad checks. So what does good codebased

8:35

design look like? I've talked about this

8:36

before in previous AI engineer talks

8:38

I've given which are deep modules. These

8:40

are modules that hide complex behavior

8:42

behind simple interfaces. This is a John

8:45

ouster idea from the philosophy of

8:47

software design. If we look at these two

8:49

modules, we've got A which has a large

8:53

implementation hiding behind a tiny

8:55

little interface at the top. Okay? And

8:58

then B is a large interface, lots of

9:00

functions you can call and those

9:02

functions individually don't do very

9:03

much. Does that make sense? Yeah. Now,

9:07

if you have a deep module like a here,

9:10

you're going to have fewer structure

9:12

sensitive tests because you're hiding

9:15

more of the implementation behind that

9:17

interface. If it's just testing at that

9:19

interface, you're going to get better

9:20

tests. And so, your job here is to force

9:23

the agent to use that little interface

9:26

instead of reaching into the

9:28

implementation to test these weird

9:29

implementation details.

9:32

So, I've got a skill for this.

9:34

You can have like the weirdest vibecoded

9:38

like codebase, the crappiest codebase

9:40

that you've ever set your eyes on and

9:41

you can run this skill on it and it will

9:43

make it better. What this does is

9:45

essentially gives you opportunities for

9:46

deepening modules and kind of looks like

9:50

this. Raise your hands if you've used

9:51

this skill. By the way, not sure how

9:53

many of my folks are in this room. Yeah.

9:55

Okay. It's really freaking nice.

9:57

Essentially gives you a HTML document.

9:59

So, I'll get out of the way here of all

10:01

of the different um potential

10:03

opportunities it sees. So, we can see

10:05

here we have a before and we have an

10:07

after where we're sort of like reducing

10:09

duplication. We're creating a nice deep

10:11

testable module. And then you can go

10:13

ahead and implement that. And attached

10:15

to this, there's also this kind of

10:17

language that I've put together for

10:18

describing modules. Because like if you

10:22

ever try and read up about how to

10:24

structure a codebase, you're going to

10:25

find 20 different approaches and they're

10:27

all going to be called DDD. And like

10:30

what you need is a consistent language

10:32

that you can use in your team to talk

10:33

about this stuff. And so I have a little

10:35

codebased design skill that defines what

10:37

locality is, defines what leverage is,

10:40

defines what a seam is. I was using

10:42

seams before they were cool. And what

10:44

locality means is kind of how uh well

10:49

located together all of the code is. How

10:52

can you change like a small change in

10:53

one module and have it ripple out? And

10:56

also leverage is what you get when you

10:58

have a deep module because the caller,

11:01

the person who's actually calling that

11:03

module gets a lot of value of calling a

11:06

simple function. Both of those are very

11:08

good in code bases and good for agents

11:10

too, it turns out. But I'm sort of

11:13

describing all of these highluting

11:15

coding standards. But how do we actually

11:18

make sure the agent does them right? How

11:21

do you make sure the agent creates deep

11:23

modules and creates good tests and

11:25

doesn't write these crap to logical ones

11:27

or structure sensitive tests?

11:30

Well,

11:32

I do think most people get this wrong.

11:35

And

11:36

my first piece of advice is don't put

11:39

coding standards in your implement

11:41

agent. Okay, let me explain this. If you

11:45

imagine the implement agent kind of

11:46

looks like this where this is all of the

11:49

things the agent needs to be able to do

11:51

in its single context window. It needs

11:53

to be able to explore like to look for

11:55

the code that it's going to change. It

11:57

then needs to actually change it. So

11:59

make the updates to the files in the

12:00

green and then it needs some budget for

12:03

actually debugging the thing. So for

12:05

running those uh automated checks, for

12:07

actually checking and verifying that it

12:08

works.

12:10

Now this is quite a lot of work it turns

12:13

out. And if you try to impose your

12:15

coding standards on it as well, it's

12:18

going to perform worse.

12:21

So implementation is overloaded. That's

12:23

the mental model I want you to have. And

12:25

so can we find a way to impose those

12:28

coding standards in a way that isn't so

12:29

overloaded? Well, this is my effort.

12:32

This is my code review skill. And it

12:35

receives a diff and it reads a file

12:38

inside the repository called coding

12:40

standards which you can write, you can

12:42

customize and then it checks if the code

12:45

follows those standards.

12:47

And so if we look at the reviewer agent

12:50

here, it also crucially runs it in a sub

12:52

agent. So it's got its own context

12:54

window to kind of handle here. It's got

12:56

its own budget. This one it needs to do

12:59

some exploration, right? Because sure it

13:02

receives the diff so it knows exactly

13:04

where it's located, where the code is,

13:06

but it should probably do a bit of

13:07

exploration just so it has the wider

13:08

context, understands the code, but it

13:11

doesn't need to do any implementation,

13:13

doesn't need to do any debugging. So

13:15

while implementation is overloaded,

13:17

review is actually underloaded. So it

13:20

doesn't have that many jobs to do. This

13:22

means you can pile in a bunch of coding

13:24

standards to it and it will do a much

13:26

better job than if you try to do it with

13:28

implement.

13:29

So, I think of this, and this is

13:32

uncomfortable, right? Because we we all

13:33

want to be able to just get good code

13:35

out the first time, but I think of this

13:38

as the twopart process for writing good

13:40

code, which is implement, you make it

13:43

work, and then code review. You actually

13:45

make it good. You impose your coding

13:47

standards. And for, you know, the retro

13:50

developers among us, this is essentially

13:51

a red green refactor approach. We use

13:54

one context window to make it okay. Do

13:56

the red green and then we do another

13:58

context window to refactor it. That's at

14:00

least how it works in my head and it's

14:02

been very successful for me. This means

14:05

that when you have coding standards, you

14:07

don't put them in global scope. You

14:09

don't put them in agents.mmd because

14:12

then they sort of drown out your

14:13

implement. It may read them, it may not.

14:16

You put them in coding standards.mmd and

14:18

that way just the code review agent does

14:20

it.

14:22

Now, I've got another idea here, which

14:24

is I've been talking to lots of people

14:26

today. Lots of people saying, you know,

14:27

I've been talking about review and

14:28

automated review increased, you know,

14:30

fixing the PR bottleneck. So many folks

14:33

say, "Oh, yeah, we just use a third

14:34

party service. We use a cursor bug bot.

14:36

We use code rabbit or something like

14:38

that." I think that I've I've really

14:41

tried to make a generic code review

14:44

skill in the past that finds all the

14:47

bugs and does security review and that

14:49

kind of thing. It turns out it's really

14:51

really hard because you either make it

14:53

too general and it just gives you false

14:55

positives that aren't actually relevant

14:56

to your use case or you make it too

14:59

specific. You say, "Okay, find all the

15:01

TypeScript stuff and then Rust people

15:02

can't use it." So I would say don't

15:06

outsource automated review. Build your

15:08

own. Build up your own coding standards

15:10

over time. Share them across your team.

15:13

And if you have an opportunity to impose

15:15

coding standards, if you've got some

15:16

docs sitting around that no one reads,

15:18

this is the place to put them in. And

15:21

also when you have this automated

15:24

reviewer, a really natural inclination

15:26

for lots of people is to say, "Oh yeah,

15:28

my code review agent, what it does is it

15:30

reads the code and then it comments on

15:32

the PR."

15:34

[sighs] So what your code review agent

15:36

is doing in that case is it's providing

15:38

more work for the human reviewer. The

15:41

human reviewer then has to read all of

15:42

these verbose comments and figure out,

15:44

okay, do we implement this? Do we

15:45

implement that? The reviewer should

15:47

commit. It should make fixes. So, it

15:50

should actually change the things that

15:52

it finds because then when the human

15:54

comes around, you're reviewing a really

15:56

nice artifact. If it finds anything that

15:58

it has any questions over, then of

16:00

course it can comment. But the default

16:02

should be commits.

16:04

Stop trying to oneshot good code.

16:07

Stop trying to make the implement agent

16:09

the only thing that you do and go,

16:11

"Okay, I'm going to force it to be

16:12

amazing." It takes a little bit of, you

16:14

know, thinking your way out of there,

16:15

but once you realize it, it is fabulous.

16:19

So, okay, with all of that process,

16:22

we've run our automated checks. We've

16:23

now run our automated review to make

16:25

sure the automated checks aren't lying.

16:28

How do we then maximize the PR's quality

16:30

in terms of human review? How do we get

16:32

it like working the best it can? So, we

16:35

need a human friendly PR. And this is a

16:39

new skill uh coming into the repo which

16:41

is currently in progress, but I'll be

16:43

releasing it soon, which is the PR

16:44

skill. This is one I've been mulling

16:46

over for a long, long time. I haven't

16:47

quite figured out what the

16:48

state-of-the-art is. And I've realized

16:51

the best way to make a PR skill is just

16:53

to steal all the best ideas that

16:55

everyone's got. And it's very nice. Now,

16:59

what does a good PR body look like? How

17:02

would you recreate this skill on your

17:03

own? Well, the first principle is some

17:06

reviews are more important than others.

17:09

Not every review is essential, right?

17:14

And once you understand this, you

17:16

realize, okay, that means I can focus my

17:18

energy on the really important reviews.

17:20

But how do we categorize that? Well, you

17:23

got to think about the PR as using this

17:26

AWS terminology, which is is it a

17:28

one-way door or is it a two-way door?

17:31

Now, most PRs that you have will be

17:33

two-way doors. You can merge the PR and

17:36

then always pull it back later. It's the

17:38

glorious benefit of being a software

17:40

engineer as opposed to a civil engineer,

17:42

right? Mostly when you're a civil

17:43

engineer, it's a it's a one-way door,

17:45

right? If you get something wrong, that

17:46

bridge is going down. But if you have a

17:49

two-way door, it means that you can

17:51

easily revert the change. Now, that

17:53

might be more um

17:56

bit more nuanced than you might expect.

17:58

It might be that a very simple change

17:59

accidentally blasts out an email to

18:02

60,000 people or something in which case

18:03

that is a one-way door. You want to

18:05

review that very very carefully.

18:06

Involves expensive migrations or data

18:09

loss. That is a one-way door. Review the

18:11

hell out of that PR. But also tied on to

18:14

that, we need to understand the blast

18:16

radius of this PR. What can go wrong?

18:19

And if things do go wrong, how bad is

18:21

it? And this means I end up with a nice

18:24

little sort of summary right at the

18:26

bottom of all of my PRs, which is the

18:27

merge danger. I can see this one is a

18:29

two-way door. It blast radius is

18:32

localized. And so I can see, fantastic.

18:34

I don't need to pay that much attention

18:35

to this. I'm just going to sort of

18:37

review it a little. That's really

18:38

important.

18:40

Next, we need to understand what the PR

18:42

is even doing, right? And I've tried

18:44

lots of different ways of figuring this

18:46

out, and the best thing I've come up

18:48

with is using pseudo code. Now, a huge

18:53

um point of gratitude here to the show

18:56

me skill from the human layer skills

18:58

repo by Dex Holley. This is a phenomenal

19:00

skill that just essentially dispenses

19:02

with most text and shows things to you

19:05

in images and diagrams instead. This

19:08

makes it a lot easier to grasp actually

19:10

what's changing and why it's changing.

19:12

So you get the kind of standard sort of

19:14

set of like mermaid diagrams and UML for

19:17

you know this is a sort of sequence of

19:19

things that happened. You also just get

19:21

these lovely simple ones like this for

19:23

instance. We can look at this and go

19:24

okay we're working in a CLI. We can see

19:26

a new command has been added and we've

19:28

got two new things little flags up the

19:31

top here. Just little summaries like

19:32

this. It really does make a massive

19:34

difference. It's hard to overstate. So

19:36

you're trying to like make understanding

19:39

the why as fast as possible.

19:43

And I think a third principle here is

19:46

something you should be thinking about

19:47

whenever you do human review because

19:50

because we're not doing like

19:54

um because our processes now are so sort

19:59

of streamlined and all we're all

20:01

collaborating around these same skill

20:03

files, these same steering files. We're

20:06

all building an environment for our

20:07

agents to operate in together. You

20:09

should think of the process that

20:11

produces your code as just as important

20:13

as the code itself. In other words, when

20:16

you do a human review, you're not just

20:18

reviewing the code, you're reviewing the

20:19

system that creates it. And the theory

20:22

here is that you never want to write the

20:24

same comment twice, right? You never

20:27

want to catch the agent doing the same

20:29

thing over two PRs. And so, what's the

20:32

mechanism by which you can make your

20:34

human review matter? Well, this is a new

20:36

skill. This is called retro. Retro for

20:39

retrospective. You essentially take a

20:41

session that you've done. It can either

20:43

be like a single um agent session or it

20:45

can be a PR plus the session or you can

20:47

just get it to look at okay look at all

20:50

of the PRs that we've done over the last

20:51

week. All of the reviews, pull them all

20:54

in. Let's do a retrospective on them and

20:56

it will suggest automated checks and

20:59

coding standards to make the next one

21:02

better. So this is the compounding

21:04

effect where you essentially by doing

21:06

human review you're making the quality

21:08

of the next human review higher and

21:10

you're sort of saving less work from

21:12

yourself next time. And retro is a

21:14

really smart skill. It adds a bunch of

21:16

stuff. So obviously it suggests

21:18

automated checks. It suggests updates to

21:21

coding standards.md. It does other smart

21:24

stuff too. So it looks at navigation

21:26

pointers. How easily did the agent find

21:28

its information? Can we provide a

21:30

pointer inside agents.mmd to help it out

21:32

next time? It looks at tool economy. Are

21:35

there different tools that we're using

21:37

in the session that can, you know, could

21:39

be made more token efficient? It's

21:41

amazing how many things this catches

21:42

actually because those are often really

21:44

hard to debug from the outside. It just

21:46

looks at bloat as well. So, are there

21:48

bloated steering files? Are there

21:50

bloated skills that contribute to these

21:52

bad results? Can we make them more

21:54

organized?

21:56

So that's the goal is to make human

21:58

review faster. We do that by layering up

22:01

automated checks. We're layering up

22:03

automated review. And we make the human

22:06

review as painless, as simple, and as

22:08

kind of optional as we need it to. You

22:11

really don't need to review every single

22:12

two-way door. Every single oneway door

22:15

you do.

22:16

And so these are my skills.

22:19

Aihero.dev/skills.

22:21

I'll be shipping version 1.3 this week.

22:24

It has been glorious hanging out with

22:25

you. It's been a really nice conference.

22:26

I'm going to be outside in the lobby if

22:28

anyone wants to have a chat. Uh, thank

22:30

you so much for having me. Thank you,

22:32

Paris.