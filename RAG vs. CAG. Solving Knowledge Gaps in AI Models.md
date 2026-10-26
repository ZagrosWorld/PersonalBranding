ref: [RAG vs. CAG: Solving Knowledge Gaps in AI Models](https://www.youtube.com/watch?v=HdafI0t3sEY&list=PLOspHqNVtKADe2YWKvnuqWbddubJZvQf0&index=39)

0:00

Left to their own devices, large language models have a bit of a knowledge problem.

0:04

If a piece of information wasn't in their training set, they won't be able to recall it.

0:10

Maybe something newsworthy that happened after the model completed training,

0:14

such as who won the 2025 Best Picture at the Oscars, or it could be something proprietary like a client's purchase history.

0:22

So to overcome that knowledge problem, we can use augmented generation techniques.

0:31

For example, retrieval.

0:35

So retrieval, augmented generation, otherwise known as

0:41

RAG

0:42

Now how does that work?

0:44

Well, essentially we have here a model and the model is going to query an external searchable knowledge base.

0:56

Here's where we've got our knowledge and that's going to return portions

0:59

of relevant documents to provide additional context.

1:04

So we get the documents, we get some context, and we pass that to the LLM model

1:11

to update its knowledge, if you like, and that updated context, that's used to generate an answer.

1:19

Anora

1:21

that won best picture this year, probably got it out of that data set.

1:24

But retrieval isn't the only augmented generation game in town.

1:30

Another one is cash augmented generation or CAG.

1:38

Now CAG is an alternative method.

1:40

So rather than querying a knowledge database for answers, the core idea of CAG is to preload the entire knowledge base.

1:49

So we take everything we know and we put it all into the context window.

1:57

All of it.

1:58

The Oscar winners, last week's lunch special at the office cafeteria, whatever you want.

2:03

So rather than feeding the model just curated knowledge,

2:07

we are feeding the model everything, not just the stuff we deemed relevant to the query.

2:14

So RAG versus CAG.

2:17

Let's get into how these two things work.

2:20

the capabilities of each approach, and an enticing game to test your own knowledge,

2:25

and let's start with RAG.

2:28

So RAG is essentially a two-phase system.

2:30

You've got an offline phase where you ingest and index your knowledge, and then you've got

2:35

an online phase where you retrieve and generate on demand.

2:38

And the offline part, pretty straightforward.

2:41

So you can start with some documents.

2:42

So this is your knowledge.

2:44

This could be Word files, PDFs, whatever.

2:48

and you're going to break them into chunks and create vector embeddings for each

2:55

chunk using the help of something called an embedding model.

3:04

Now that embedding model is going to create embeddings and it's going to store them

3:10

in a database, and specifically this is a vector database where the embeddings are stored.

3:20

So you've essentially now created a searchable index of your knowledge.

3:25

So when a user prompt comes in from the user, this is where the online phase of this is going to kick in.

3:33

So, first thing that's going to happen is we're going to go to a RAG retriever.

3:40

and that RAG retriever is gonna take the user's question and it's gonna turn it into

3:45

a vector using the same embedding model that we used earlier,

3:50

and that's gonna perform a similarity search of your vector database.

3:56

Now that's gonna return the top K most relevant document chunks from here that are related to this query.

4:02

There might be something like three to five passages that are most likely to contain the answer to the user's query,

4:09

and we're gonna take those chunks and we're gonna put them

4:13

into the context window of the LLM alongside

4:20

the user's initial query and all of this is then gonna get sent to the large language model.

4:28

So the model is gonna see the question the user submitted plus

4:33

these relevant bits of context and use that to generate an answer.

4:38

We're basically saying to the model, here's the question, here's some potentially useful

4:42

information to help you answer it that we got out of this vector database, off you go.

4:47

And the beauty of RAG is that it's very modular, so you

4:51

can swap out the vector database, you could swap out a different embedding model, or you

4:56

could change the LLM without rebuilding this entire system.

5:01

That's RAG.

5:03

What about CAG?

5:04

Well, CAG takes a completely different approach.

5:08

So instead of retrieving knowledge on demand, you front load it all into the model's context all at once.

5:15

So we'll start again with our documents.

5:18

This is all of our gathered knowledge.

5:21

And we're gonna format them into one massive prompt that fits inside of the model's context window.

5:31

So here it's gonna fit into this.

5:32

Now, this could be tens or even hundreds of thousands of tokens

5:38

and then the large language model is going to take this massive amount of input and it's going to process it.

5:47

So effectively this kind of knowledge blob is going to be processed in a single forward pass

5:52

and it's going to capture and store the model's internal state after it's digested all of this information.

5:59

Now this internal state blob, it's actually got a name, it's called the KV cache, or the key value cache,

6:09

and it's created from each self-attention layer and it represents the model's

6:13

encoded form of all of your documents, all of your knowledge,

6:17

so it's kind of like the models already read your documents and now it's memorized it.

6:23

So when a user submits a query in this situation then we take all of this KV cache

6:31

and we add the query to it and all of that gets sent into the large language model.

6:39

And because the Transformers cache has already got all of the knowledge tokens in it,

6:43

the model can use any relevant information as it generates an answer without having to reprocess all of this text again.

6:52

So the fundamental distinction between RAG and CAG comes down to when and how knowledge is processed.

6:59

With RAG, We say, let's fetch only the stuff that we think we're going to actually need.

7:06

CAG, that says let's load everything, all of our documents up front and then remember it for later.

7:12

So with RAG, your knowledge base can be really, really large.

7:16

This could be millions of documents stored in here because you're only retrieving small pieces at a time.

7:24

The model only sees what's relevant for a particular query.

7:28

Whereas with CAG you are constrained by the size of the model's context window.

7:35

Now a typical model today that can have a context window of something like 32 ,000 to 100 ,000 tokens.

7:44

Some are a bit larger than that but that's pretty standard.

7:47

It's substantial but it's still finite and everything all of these docs need to fit in that window.

7:54

So let's talk about capabilities of each approach and we're going to start with accuracy.

8:00

Now, RAG's accuracy is really intrinsically tied to a particular component.

8:05

When we talk about accuracy with RAG, we are talking about the retriever.

8:12

That's what's important here, because if the retriever fails to fetch a relevant document,

8:17

well then the LLM might not have the facts to answer correctly,

8:21

but if the retriever works well, then it actually shields the LLM from receiving irrelevant information.

8:28

Now, CAG, on the other hand, that preloads all potential relevant information.

8:33

So it guarantees that the information is in there somewhere, I mean,

8:35

assuming that the knowledge cache actually does contain the question being asked,

8:39

but with CAG, all of the work is handed over to the model

8:47

to extract the right piece of information from that large context.

8:52

So there's the potential here that the LLM might get confused or it might mix in some unrelated information into its answer.

8:59

So that's accuracy.

9:00

What about latency?

9:02

Well, RAG, that introduces an extra step, namely the retrieval into the query workflow and that adds to response time.

9:11

So when we look at latency with RAG, it's a bit higher,

9:15

because each query incurs the overhead of embedding the query and then

9:19

searching the index and then having the LLM process the retrieved text.

9:24

But with CAG, once the knowledge is cached, answering a query

9:28

is just one forward pass of the LLM on the user prompt plus the generation.

9:33

There's no retrieval lookup time.

9:35

So when it comes to latency, CAG is going to be lower.

9:40

Alright, what about scalability?

9:43

Well, RAG can scale to as much as you can fit into your vector database.

9:49

So we can have some very large data sets when we are using RAG

9:56

And that's because it only pulled a tiny slice of the data per query.

10:00

So if you have 10 million documents,

10:03

you can index them all and you can still retrieve just a few relevant ones for any single question.

10:09

The LLM is never going to see all 10 million documents at once, but CAG, however, that does have a hard limit.

10:16

So with CAG, the scalability restriction is basically related to the model context size.

10:24

We can only put in there what the model will allow us to fit.

10:27

And as I mentioned earlier, that's typically like 32 to 100K tokens.

10:32

So that might be a few hundred documents at most.

10:36

And even as context windows grow, as they are expected to,

10:40

RAG will likely always maintain a bit of an edge when it comes to scalability.

10:45

One more, data freshness.

10:46

Now, when knowledge changes, RAG, that can just, well, it can just update the index very easily.

10:54

So it doesn't take a lot of work to do that.

10:57

It can update incrementally as you add new document embeddings or as you remove outdated ones on the fly.

11:04

It can always use new information with minimal downtime.

11:09

But CAG, on the other hand, that is going to require some re-computation when anything actually changes.

11:17

If the data changes frequently, then CAG kind of loses some of its appeal

11:21

because you're essentially reloading often, which is going to negate the caching benefit.

11:26

All right, so let's play a game.

11:28

It's called RAG or CAG.

11:30

Now I'm gonna give you a use case and you're gonna shout out

11:34

RAG if you think retrieval augmented generation is the best option,

11:39

or you'll yell out CAG if you think cache augmented generation is the way to go.

11:44

Ready? Alright.

11:45

Scenario one, I am building an IT help desk bot.

11:51

So users can submit questions and the system's gonna use a product manual to help augment its answers.

11:57

Now, the product manual is about 200 pages.

12:00

It's only updated a few times a year.

12:02

So, RAG or CAG?

12:06

Don't be shy.

12:07

Getting acronyms at the screen is an entirely normal process.

12:11

All right, I'm gonna imagine that most people here are probably saying...

12:17

CAG for this one.

12:19

The knowledge base, in this case the product manual, it's small enough to fit in most LLM context windows,

12:25

the information is pretty static so the caches need to be updated very frequently,

12:29

and by caching the information we'll be able to answer queries faster than if we had to query a vector database.

12:36

So I think CAG is probably the answer for this one.

12:39

What about scenario two?

12:41

So with this one you're going to be building a research assistant for a law firm.

12:46

Now the system needs to search through thousands of legal cases

12:50

that are constantly being updated with new rulings and new amendments.

12:54

And when lawyers submit queries, they need answers with accurate citations to relevant legal documents.

13:00

So for this one, RAG or CAG.

13:04

I think RAG is the way to go here.

13:10

The knowledge base in this case, it's massive and it's dynamic with this new content been added all the time.

13:16

So attempting to cache all this information would quickly exceed most models context windows

13:20

and also that requirement for precise citations to source materials

13:25

is actually something that RAG naturally supports through its retrieval mechanism.

13:29

It will tell us where it got its information from.

13:33

And also the ability to incrementally update the vector database as new legal documents emerge

13:38

means that the system always has access to the most current information without requiring full cache recomputation.

13:44

So, rag all the way here.

13:47

One last one, one last game of RAG or CAG.

13:50

So, scenario three, you're building a clinical decision support system for hospitals.

13:56

And the idea here is that doctors need to query patient records and treatment guides and drug interactions.

14:03

And the responses need to be really comprehensive and of course, very accurate

14:07

because they're going to be used by doctors during patient consultations.

14:12

And the doctors are often gonna ask complex follow-up questions.

14:16

So RAG or CAG for that?

14:18

Well, how about...

14:21

Both.

14:22

Because in this case, the system could first use RAG to retrieve the most relevant subset from the massive knowledge base.

14:32

So pulling in specific sections of a particular patient's history and some research papers that are based on the doctor's query.

14:39

And then instead of simply passing those retrieved chunks to the LLM,

14:43

it could load all that retrieved content into a long context model that uses CAG,

14:51

creating a temporary working memory, if you like, for the specific patient case.

14:56

So it's really a hybrid approach.

14:59

RAG's ability to efficiently search enormous knowledge bases,

15:02

and then CAG's capability for providing the full breadth of medical knowledge when needed for those follow-up questions

15:09

without the system repeatedly querying the database.

15:12

So essentially, RAG and CAG are two strategies for enhancing LLMs with external knowledge,

15:19

and you'd consider RAG when your knowledge source is very large, or it's frequently updated, or you need citations,

15:26

or where resources for running long context window models are a bit limited,

15:29

but you would consider CAG when you have a fixed set of knowledge that

15:34

can fit within the context window of the model you're using,

15:37

where latency is important, it needs to be fast, and where you want to simplify deployment.

15:44

RAG or CAG, the choice is up to you.