# Concept graph
#graph

![[graph/graph.png]]

Data: `nodes.csv`, `edges.csv`. Script: `analyze.py` (networkx, matplotlib). Raw stats: `analysis.txt`. Colors = which note a concept comes from; purple = shared by more than one; red = from the research. Black = book chapters (arrows = prerequisites), yellow = processed videos, grey = pending videos (each points to its home chapter).

## What the graph says
- **Accuracy is the hub** (highest betweenness). All three videos are really about one thing: what makes answers wrong in production. Retriever misses (RAG), rotten or poisoned context (agents), and benchmarks that don't match your traffic (evals).
- **Context window bridges RAG/CAG and agents.** CAG fills the window on purpose; context rot says a full window gets used less reliably. That tension is a good cross-cutting post.
- **Per-step agent evals connect the evals video to the other two.** Checking retrieval and tool choice at each step is how you'd catch both retriever misses and context poisoning.
- **Latency vs cost vs accuracy** shows up in all three (CAG cuts latency, more tools cost accuracy, the "pick two" triangle).

## Cross-cutting post angles
1. "Bigger context windows didn't kill RAG. Here's why." (RAG/CAG + context rot research)
2. "Three places your AI gets its wrong answers: the retriever, the context, and the benchmark you trusted." (all three)
3. "How I'd test an agent: not the final answer, every step." (evals + context engineering) [FILL: real practice]

Back to [[README]]
