ref: [Why Does AI Need Access to the Web?](https://www.youtube.com/watch?v=IRtSdLX_Obw)
0:00

A few years ago, ChatGPT stormed into our lives  and brought LLMs to millions of users worldwide.

0:09

Since then, the story of AI progression  has been mostly about more advanced models  

0:16

with an ever-growing number of parameters.

0:24

Effectively, all LLMs share the same limitation.  They are pre-trained models, but the reality  

0:31

that these LLMs operate in constantly changes  from the moment they are released to the world.  

0:38

We can use this graph to see how the model's  knowledge evolves over time. It tells the story  

0:45

simply. Knowledge grows during the training  period, and then, once the model is released, it  

0:51

flatlines and it remains the same. This means that  a pre-trained model is a snapshot. The contents of  

0:58

the training data in the weights freeze on the  last day of training. But, of course, the world  

1:04

doesn't stop when the model is released. Things  like new product products come on to the market.

1:13

These products change prices.

1:19

We have new laws that are passed. And, of  course, news events that happen every day.  

1:27

The LLMs simply don't know about any of them.  And, that leads to all sorts of problems.  

1:33

Here's what that that looks like. Steve wants  to ask the LLM about the newest phone available.  

1:40

Now, we all know that some of these new phones  didn't come out yet. But, in some cases, the LLM  

1:46

might still make up an answer that it sounds  really convincing. Maybe something along the  

1:51

lines of "This phone is a huge step forward  for the phone market. It is the first phone to  

1:57

be foldable and it has a 10-day battery life and  it has no connectors. It charges via Wi-Fi. Now,  

2:04

most users will understand that this isn't  true and that the model is hallucinating.

2:12

In fact, pretty much everyone who has  ever used the chatbot is familiar with  

2:17

these confident but wrong answers by now.  Now, why did the LLM hallucinate? Well,  

2:22

it's possible, for example, that as part of  its training, the model read a few blog posts  

2:28

imagining what a future phone could look  like and use them to create this answer.  

2:34

When you think about it, this is not really  a bug related to model model's intelligence.  

2:39

It is a result of missing knowledge. The LLM  was asked about a new dynamic world that it  

2:44

didn't know about and it tried to answer based  on the historical data that it was trained on.  

2:50

The good news is that humans often realize  the error and just ignore it. No harm done.  

2:56

But AI agents, that's a different story. Because  because unlike Steve, AI agents don't have a human  

3:03

reading every answer before it gets acted  on. So, let's imagine an AI agent and an LLM.

3:19

And this can be, for example, an AI agent  suggesting purchasing decisions for an electronics  

3:25

company company. Let's say that for some reason  the AI agent asks the LLM the same question  

3:32

and it gets the same answer from the LLM. What  happens now? Well, AI agents do not react the  

3:38

same way as humans do. Humans have feelings like a  sense of shame and they don't want to disappoint.  

3:45

They have intuition. When something looks  strange, they slow down or they stop.  

3:50

But AI agents are not human. AI agents can fail  confidently, at scale, and very fast. For example,  

3:58

this AI agent might treat the answer as totally  valid, and recommend to start buying components.

4:10

And this can be, actually, in  many cases, a very costly mistake.

4:19

But, it gets even worse when there  are multiple agents working together.  

4:25

Let's say this is AI agent number  two, and AI agent number three.

4:34

For example, this could be a marketing agent,

4:40

and this could be a finance agent.

4:45

The first agent can reason incorrectly, as we saw,  and it can pass its decisions on to other agents.  

4:54

And they will, in turn, make their own mistakes.  This all happens very fast, and it's often not  

4:59

simple to find the root cause. In fact, the  biggest failures we're seeing in production AI  

5:04

systems are not about intelligence. They're about  bad data, and systems acting on information that  

5:11

is wrong, outdated, or simply made up. What we  call garbage in, garbage out, or GIGO, for short.  

5:20

I believe that the most impactful next  leap in functionality for real users  

5:24

is not about using the latest AI brain  with the largest number of parameters.  

5:29

It is about connecting the model to  the real world by giving the AI access  

5:34

to a live layer of context from the web, a robust  knowledge layer. This maximizes the chances of  

5:41

users actually getting a valid, useful response.  Let's talk about how LLMs use the knowledge layer.

5:52

The knowledge layer must provide the LLM with  web data. That is data from the internet.  

6:00

And this data needs to be fresh, reliable, and  detailed. This provides the data that's used  

6:06

by the model on top of its training data, which  is an important real-time context boost. Then,  

6:13

at the time of inference, this is used to  generate the answer to the user. Technically,  

6:19

the knowledge layer can access the internet in  in order to try and scrape the data. But, this  

6:25

is often unreliable. Websites can show CAPTCHAs  or block access altogether. It's a big fail.  

6:33

And this is because many websites use anti-bot  technologies that often block access to AI agents.  

6:40

Even if websites do allow access, the internet  was actually built for and designed for humans,  

6:46

using a mouse and using their eyes to see  creative page designs. So, it's inherently messy.  

6:52

The websites are inconsistent. And to  make things worse, the web uses HTML,  

6:57

which is heavy and complex. This makes it hard  for LLMs to understand. In order to get reliable,  

7:04

uninterrupted access to the public web data on  the internet, the knowledge layer needs to get the  

7:10

information from specialized tools. This is where  the web data infrastructure layer comes into play.  

7:16

The web data infrastructure layer feeds the  knowledge layer with large amounts of fresh and  

7:22

reliable data that is scraped from the web in real  time and then structured optimally for the LLM.  

7:29

The data in the knowledge layer typically  not stored for a long periods of time.  

7:33

For many questions, the AI asks  the web infrastructure layer  

7:38

for a fresh slice of context from on internet.  The web data infrastructure layer must scrape,  

7:44

process, and deliver the data to  the knowledge layer very fast,  

7:48

so that it can be used at the time of inference.  Keeping the knowledge layer up to date has a huge  

7:54

impact on the quality of the LLM's answers to  questions regarding current events like prices,  

8:00

products, and everything else that changes  after the model's release date. So, as we saw,  

8:06

the web data infrastructure layer plays a key part  in making sure the LLM has the fresh information  

8:12

to use. It's important that the data provided  to the knowledge layer be trustworthy. So,  

8:19

what is required to maintain high levels  of reliability and to trust the web data?

8:35

There are five elements. It needs to be grounded.  Every claim or data point must have a citation,  

8:42

a way to point back to a source that the AI  can read if needed, and that the user can later  

8:48

click on in case they want to go deeper. Think  about Wikipedia. The reason people trust it,  

8:54

even though anyone can edit it, is because every  claim has a citation you can click. Without that,  

9:01

it's just someone's opinion. Similarly, if there  is no citation, it will be hard for the user to  

9:08

trust the AI answer. Who knows? Maybe it was  made up by the LLM, like in our phone example.  

9:17

Then, the data needs to be deep. That is  to say, enough to reduce the probability  

9:24

of hallucinations. We want to give the LLM  enough context to understand the information,  

9:30

to generate a correct answer. This means that  simple one-paragraph snippets are not enough.  

9:36

Imagine asking someone to review a contract,  but only showing them the summary page.  

9:41

They might get the general idea, or they  might miss some very important clauses.  

9:47

That's what happens when we feed the LLM  snippets instead of full context. Ideally,  

9:54

we want to deliver full web pages, full  documents, full data sets, and some metadata  

10:00

describing the information itself. For example,  names of fields and formats used. We need to  

10:06

give the LLM facts and structure, not just a  bunch of text. Also, data needs to be fresh.  

10:14

It's important to deliver real-time data that is  really up to date. I mean, same as a user would  

10:22

see if they refresh they their browser at the  time the infrastructure layer scrapes the page.  

10:29

Stale data can make the LLM confidently wrong.  And this is not just theoretical. This week I was  

10:35

visiting a new city, and I asked my AI agent for  museum recommendations. I got a confident answer  

10:41

to go to a certain museum, and then when  I went on Google Maps to find directions,  

10:46

it said, "Permanently closed." I Googled, and I  found that it was actually closed 3 months ago.  

10:52

It's a good thing I actually didn't drive there.  Fresh data has different resolutions for different  

10:57

things. For example, minutes for pricing,  hours for news, and days for things like laws.  

11:06

The data also needs to be correctly formatted.  This is because scraping web pages results in  

11:11

raw HTML, and that's not a suitable format for  AI agents to ingest. It can be megabytes in size,  

11:18

so very expensive in terms of tokens,  and it contains irrelevant information  

11:23

that can confuse the AI. Things like CSS and  JavaScript, etc. In fact, giving raw HTML to an  

11:30

AI agent is kind of like buying a bed in IKEA  but not finding the instructions in the box.  

11:36

You get just a pile of wooden parts and some  bolts. The LLM needs to figure out what goes where  

11:41

before it can do anything yet useful. That  takes time and tokens and it introduces errors.  

11:47

Therefore, the web infrastructure layer needs  to format the data to be easy for the LLM to  

11:53

understand and to digest. But it also needs the  data to be compact to save on tokens. The web  

12:00

infrastructure layer converts the raw HTML into  token efficient formats like markdown language  

12:07

using bulleted lists or to structure the JSON  files that only include the relevant data.  

12:15

Lastly, the data must be timely. The web data  must be delivered quickly to the knowledge layer  

12:21

because if the context arrived after the LLM  has already provided an answer, it's too late.  

12:27

Think about what would happen if an NBA sports  commentator described every play in the game  

12:33

but the audio would come in at a 20-second  delay. Technically, it's accurate but it's  

12:37

completely useless for anyone watching the  live game. Depending on the different needs,  

12:42

required latencies can be few seconds  but sometimes even a few milliseconds.  

12:49

This means that latency is a key feature of  the web infrastructure, not just a footnote.  

12:55

If you miss any of the five elements, trust  can collapse and you're back to garbage in,  

13:00

garbage out. But if you hit all five, you have a  trustworthy web data layer to feed your AI tool.  

13:09

However, even with the right infrastructure,  the web itself can sometimes work against you.  

13:15

Let's see some of the common issues that LLMs and  agents can encounter when using public web data.  

13:21

As mentioned, AI agents must use fresh  data in order to gain their users' trust.  

13:27

Let's say we want to build a shopping AI agent.

13:39

One of its features is to do price  comparison, to check the prices of  

13:43

products from multiple retailer sites.  We will just use one for this example.

13:55

At this time, let's say that  we have a product, product X.

14:03

On the retailer site, this product is in stock,

14:11

and its price is $50.

14:16

Now, let's say that the agent scrapes  the site every day and finds product X.  

14:23

It then collects the price and the stock  availability, and sends the product price  

14:28

and stock availability to the knowledge layer  that we talked about earlier. But, retailers'  

14:35

prices and stock availability change every day,  sometimes every hour. And this is especially true  

14:42

for hot products that are in demand. These are  the same products that users are actually likely  

14:48

to ask about. In fact, the freshness of stored  e-commerce data decays at a very high rate.  

14:56

As you can see on this graph, on the Y axis, we  have freshness. High is fresh, and low is stale.  

15:03

And on the X axis, we have the time. You can see  that blog posts, for example, decay quite slowly,  

15:09

but e-commerce data decays much faster.  So, let's assume that X is a hot product,  

15:17

and in it is no longer available anymore.  It is out of stock on the retailer site.  

15:25

Let's assume that we have a  new user. Let's call him Joe.

15:33

And Joe wants to use the price comparison agent  to see if the product is ready to be purchased.  

15:41

They can query the AI agent and they may see  that the product is still in stock. But in the  

15:49

meantime, as we saw, the retailer has sold out  and does not have product X in stock anymore.  

15:55

Then, when Joe goes to the retailer site to  complete their purchase, Joe will be frustrated to  

16:02

see that the product is in fact not available and  he will lose trust in the price comparison agent.

16:13

When it comes to e-commerce, different  parts of product data are not the same  

16:17

in terms of how quickly they change.  Product specifications and descriptions  

16:22

are fairly static in nature and can be cached  for a longer periods by the knowledge layer.  

16:27

But prices and stock availability change  very frequently. So, it is best practice  

16:33

to refresh them at the time of inference. So,  let's bring this together. Here we have an LLM  

16:41

with a knowledge layer that tries to access the  web directly. Sometimes it works, but as we saw,  

16:47

sometimes website block or present CAPTCHAs or  even service disinformation. Even if data flows,  

16:55

the raw HTML format that websites provide is  hard for LLMs to use. The data is unreliable  

17:03

and the trust in the LLM can be harmed. This can  result in unhappy users or mistakes and sometimes  

17:09

costly mistakes. The knowledge layer is  only as good as the input that it receives  

17:16

and direct web access is not good enough. This  often results in GIGO, garbage in, garbage out.  

17:25

On the right, the same LLM and the same  knowledge layer, but now with a reliable  

17:31

web data infrastructure layer added. The web data  infrastructure layer handles the bot detection,  

17:38

avoids disinformation, and provides trusted web  data for your LLM that is formatted correct. Now,  

17:45

the web data that arrives at the knowledge layer  is grounded, deep, fresh, formatted, and timely.  

17:54

With trusted web data, the LLM or the AI  agent can provide answers that are true  

18:00

to what's actually happening in the real world  in real time. All this happens without guessing,  

18:06

without getting Joe excited about a product that  went out of stock, or showing Lisa the incorrect  

18:12

hotel price. So, to summarize, the hardest  part of building reliable AI systems today  

18:19

is not the AI model itself. It's building the data  layer underneath it that actually works at scale,  

18:25

in real time, against the web that was built for  humans and often resists being read by machines.  

18:32

The web infrastructure layer ensures that garbage  in, garbage out is eliminated when it comes to web  

18:38

data. If you get that layer right, and your  AI agent becomes dramatically more useful,  

18:44

you have a trustworthy system that can be  used by the demanding users out in the world.