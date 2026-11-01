ref: [What Is Chunkless RAG? How Docling & AI Agents Navigate Documents](https://www.youtube.com/watch?v=vRZNJWw78BQ&list=LL&index=3)

0:00

Say you hand a model a 200-page annual report and ask it one specific question,

0:05

something like, what changed in the revenue recognition policy this year, and where does the report explain why?

0:11

That's a normal question.

0:12

A person who knows the document could answer it in about two minutes.

0:15

They'd flip to the right section and read it.

0:17

But watch what the machine does to answer the same thing,

0:20

because the usual approach throws away the one thing that we would use to make the question easy.

0:25

The usual way to do this is retrieval augmented generation, or RAG.

0:29

You take the document and you cut it into chunks.

0:31

Maybe every 500 words, maybe by paragraph.

0:35

You then turn each chunk into a vector.

0:38

Store all of them, and when a question comes in, you turn that question into a vector as well,

0:43

and you pull back the handful of chunks that look the most similar.

0:46

Those go into the model's context, and it answers from them.

0:50

This is useful, and it's cheap, and for a lot of questions, it's all you really need.

0:55

The strain shows up when one big structured document shows up.

0:59

The moment you cut it into chunks, you've discarded how it was put together.

1:02

A heading gets separated from the paragraphs it was introducing.

1:05

A table gets split from the sentences that say what the table means.

1:08

And if the answer lives across multiple different sections,

1:11

similarity search has no idea those sections belong together because it was only ever comparing small blobs of text.

1:18

You get fragments back and the model has to guess how they can relate.

1:21

But that document was never a pile of text to begin with.

1:25

Somebody wrote it as a structure.

1:27

There's a title,

1:29

headers,

1:33

sections, subsections, there's paragraphs, tables, images, all of which are underneath this tree structure.

1:40

The author already organized the information for you.

1:43

Chunking takes that tree and flattens it so that we can do a similarity search over those flat sections,

1:48

but we end up destroying the structure and then spend a lot more effort trying

1:53

to recover the relationships that were sitting right there the whole time.

1:57

So let's think about another way to find the right material.

2:00

Don't flatten the document, keep the tree.

2:02

And let the model reason its way to the right part instead of matching by similarity.

2:07

Think about how you'd actually answer that revenue question for yourself.

2:11

You wouldn't read all 200 papers of the document.

2:14

You'd open the table of contents, maybe find the section on accounting policies, flip to it, and then read just that section.

2:22

If it pointed to a footnote, you may follow the reference.

2:24

You'd navigate through the document, and that's the model that an agent can do as well.

2:35

It starts with an outline of the tree where each section comes with a short summary

2:39

so that it can see the shape of the document without reading the body.

2:43

It reasons about which section is most likely to hold the answer, opens just that one and reads it.

2:49

If that's enough, it answers the question.

2:51

If not, it can pick the next section and it keeps going a few steps at a time until it has what it needs.

2:57

Two things fall out of this that are hard to get with just flat chunks.

3:02

First, context comes along for free.

3:04

When the agent is reading a paragraph, it still knows which section that paragraph lives in

3:09

and which subsection because it walked the entire tree.

3:13

The headings above it are part of that path.

3:15

A chunk pulled by similarity search has no idea where it came from.

3:20

Second, you can answer questions that span the whole document.

3:23

If the policy is defined in one section and reasoning is three sections later,

3:27

the agent can still hold its place, go read the other branch and come back.

3:31

It's moving around the map.

3:33

Similarity search just hand you the pieces that happen to look similar to your query.

3:37

There's another benefit as well.

3:39

The agent isn't doing less total work.

3:41

Walking the tree means several passes and that adds up.

3:45

What changes is what ends up in front of the model before it finally answers.

3:49

Instead of the entire document or just a handful of chunks that have lost their place in the document,

3:54

the model gets one relevant section with its heading still on it.

3:58

It's reasoning over the right material and its right shape.

4:01

And tends to mean cleaner answers with fewer of those moments where it

4:06

invents something from disconnected fragments.

4:09

Everything I just described depends on actually having the tree.

4:13

And that's the hard part because most documents show up as PDFs, which

4:17

are basically just instructions for placing characters and figures onto a page.

4:22

There's no clean structure in there to walk.

4:25

This is the job that Docling does.

4:27

You give it a PDF.

4:32

And you get back a Docling document.

4:42

Which is gonna be that structured tree, real sections and headings, reading

4:46

order being preserved, tables that are still tables.

4:50

The PDF format buries the hierarchy that the author has put in and Docling reconstructs it.

4:56

Once you have that object, the Docling agent.

5:05

It can work on that structure directly.

5:08

It can write, edit, extract fields, and enrich sections.

5:12

It includes an agent that does exactly the navigation that I just walked through.

5:16

The project calls this Chunkless RAG.

5:26

Which is a good description, same goal as ordinary retrieval, find the right material and ground the answer in it.

5:33

But it gets there by reasoning over the document structure instead of chopping it up into chunks and matching by similarity.

5:40

This is still retrieval.

5:41

It just keeps the document whole while you're doing it.

5:44

It isn't free though.

5:46

You need a good tree before any of it works and parsing real world documents into clean structure is a hard problem.

5:53

That's most of the engineering.

5:55

Reasoning through the structure also takes more back and forth with the model than a single vector lookup does.

6:01

So there's a lot more latency and more calls.

6:04

The chunk-based retrieval is still the right tool a lot of the time.

6:08

If you've got millions of documents and a fuzzy find me anything about X kind of question, similarity search is hard to beat.

6:15

The structure approach earns its keep on long organized documents where

6:19

precision matters and the connections between parts are what you're after.

6:24

In a lot of real world system, you'd use both, similarity search to find the right document, structure to navigate inside of it.

6:31

So that's the real choice.

6:33

Both of these are retrieval.

6:35

The question is whether you chop the document into pieces and match by

6:39

similarity, or keep it whole and reason through its structure.

6:43

The author already drew the map, document gives it back to you, and an agent can now follow it.