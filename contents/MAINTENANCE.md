# Maintenance checklist
#index

Keep the book, path and graph in sync. Run through this every time something is added.

## New source video added to the vault
1. Get title and channel (YouTube oEmbed) and length (`lengthSeconds` on the video page, else last transcript timestamp, marked `~`).
2. Pick one home chapter. If nothing fits, add a chapter and renumber nothing: append it to its part.
3. Update `/workspace/scribe/build_book.py` (V and C lists) and rerun it. That regenerates:
   - [[book/outline]]
   - [[book/chapters/...]] pages
   - [[study-path]] (order, lengths, totals)
   - `graph/nodes.csv` and `graph/edges.csv` chapter and video nodes
4. If the new chapter changes prerequisites, check the "Why here" lines and the checkpoint questions in [[study-path]].
5. Rerender the graph: `cd graph && python analyze.py`. Update the "What the graph says" text in [[graph/graph]] if the hubs change.
6. Update the count in [[README]].

## Source processed (clean transcript, note, research, posts written)
1. Add files under `sources/`, `notes/`, `research/`, `posts/` with the same slug.
2. Set the slug in build_book.py so the video shows as **done**, rerun it.
3. Add a row to the "By source" table in [[README]].
4. Add concept nodes and edges for the note to the graph CSVs, then rerender.
5. Add the research links to `/workspace/scribe/sources.tsv`.

## New post added
1. Put it in `posts/<slug>.md` with credit line, hashtags and posting time (Tehran time).
2. Add it to the posting calendar in [[README]].
3. Check that the chapter page's "Posts available" lists it (rerun build_book.py).

## Rules that always apply
- No invented numbers, employers, quotes or testimonials. Use `[FILL]`.
- Credit the video. Posts are Mahdi's take, not his research.
- Nothing gets posted from here. Mahdi publishes himself.
