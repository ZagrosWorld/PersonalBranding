---
title: "The Data Context Layer for Agents"
speaker: ["Yoni Michael", "Brandon Callender"]
company: Typedef
date: 2026-10-11
url: https://www.youtube.com/watch?v=KhRjivBSwiw
batch: "Agent Context Management & Simulation"
format: "workshop (~106 min: 26 min talk, then hands-on notebooks with Q&A)"
tags: [context-graph, data-engineering, code-graph, evals, tool-adoption, neo4j, pass-hat-k]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# The Data Context Layer for Agents — Yoni Michael & Brandon Callender (Typedef)

Names come from metadata.
- **Caption renderings:** "Yonyi Michael", co-founder ([0:13](https://youtu.be/KhRjivBSwiw?t=13)); "Brandon Calendarer", founding engineer ([0:21](https://youtu.be/KhRjivBSwiw?t=21)); Typedef as Typede or typed defeaf; Qdrant as "quadrant"; grep as GP, grap or grip; Pydantic as pyantic or Fidantic; Cypher as "cipher".
- **Coverage:** all 2892 available caption segments read (0:13–106:18), in full across three reads.
- **Caption gaps (cause unknown, not audio-checked):**
  - Hand-over and setup: 26:45–27:02, 36:31–36:43, 36:50–37:05.
  - During Q&A: 48:42–48:56, 52:31–52:59, 77:43–77:54, 95:57–96:09.
  - End: 106:02–106:18.
- The slides were hard to see in the room: the speaker asked for the "lights" off ([16:03](https://youtu.be/KhRjivBSwiw?t=963)).

## Part 1: Yoni, the data context layer
- Typedef is building the "trust layer for data agents" ([1:15](https://youtu.be/KhRjivBSwiw?t=75)). Thesis: "the model isn't the bottleneck" ([1:56](https://youtu.be/KhRjivBSwiw?t=116)); missing context is.
- Coding agents fail on data at three tasks:
  - "impact analysis" ([4:04](https://youtu.be/KhRjivBSwiw?t=244))
  - join recommendations
  - safe transformation changes
- **"grain"** ([6:00](https://youtu.be/KhRjivBSwiw?t=360)) means what one row represents.
  - Example: row count jumps "40%" overnight ([6:47](https://youtu.be/KhRjivBSwiw?t=407)). The agent writes valid SQL but reports the wrong root cause. Really, an upstream change turned a one-to-one join into "one to many" ([7:07](https://youtu.be/KhRjivBSwiw?t=427)).
  - Grain isn't stored in the data.
- **Obvious fixes that fail:**
  - Giving the agent the dbt/Airflow code: context gets re-derived probabilistically every session.
  - Database MCP access: it sees rows but not their meaning.
- **"four facts"** ([9:17](https://youtu.be/KhRjivBSwiw?t=557)): grain, join safety, metric meaning, relationships/dependencies. Make them computable and queryable.
  - Domains can be discovered by clustering lineage, shared keys and naming.
- **How the facts are produced:** deterministic first, LLM only for ambiguity and names.
  - Parse SQL to the AST; compute grain with "relational algebra" ([23:18](https://youtu.be/KhRjivBSwiw?t=1398)).
  - Profile tables to verify join-key uniqueness (cardinality).
  - LLM names and summarizes.
- **Storage:** a graph refreshed "atomically" on each commit ([14:33](https://youtu.be/KhRjivBSwiw?t=873)). Agents pull a subgraph in one traversal instead of context stuffing. Edges carry provenance (materialized by, has semantic definition).
- **Use cases:**
  - Pre-flight blast radius: a monthly-to-weekly grain change would produce a "4x" ARR value ([18:29](https://youtu.be/KhRjivBSwiw?t=1109)), caught "pre-flight" ([18:52](https://youtu.be/KhRjivBSwiw?t=1132)).
  - Joins: flags "7x" fan-out ([19:35](https://youtu.be/KhRjivBSwiw?t=1175)) or a silent "12%" row drop ([19:39](https://youtu.be/KhRjivBSwiw?t=1179)).
  - Safe changes: dropping a "paid" predicate would silently redefine a metric across three dashboards.
- **Eval:** "eval driven" development ([21:13](https://youtu.be/KhRjivBSwiw?t=1273)) on isolated environment clones, with pass/fail checks plus some LLM-as-judge. Task success is "almost 35 points" higher with the layer, same model ([22:01](https://youtu.be/KhRjivBSwiw?t=1321)).
- **Five patterns:**
  1. Deterministic when you can.
  2. "store evidence not conclusion" ([23:36](https://youtu.be/KhRjivBSwiw?t=1416)).
  3. Traversal beats prompt stuffing.
  4. Own the tool surface: curated tools beat a "buffet" of off-the-shelf MCPs ([24:25](https://youtu.be/KhRjivBSwiw?t=1465)).
  5. Invest in evals early.

## Part 2: Brandon, workshop on a code context graph (Qdrant Rust code)
- **Problem:** grep for "posting list" ([29:17](https://youtu.be/KhRjivBSwiw?t=1757)) returns two exact matches plus a dozen lookalikes. Text has no identity. The goal is determinism more than correctness.
- **Context levels** ([32:53](https://youtu.be/KhRjivBSwiw?t=1973)): 1 = grep/glob, 2 = semantic and lexical search (flat ranked list), 3 = traversable graph.
- **Rungs:** "rung zero" ([34:23](https://youtu.be/KhRjivBSwiw?t=2063)) is syntax (tree-sitter, [34:34](https://youtu.be/KhRjivBSwiw?t=2074)); rung 1 is resolution via rustdoc JSON ("cheating" because Rust gives it for free, [35:13](https://youtu.be/KhRjivBSwiw?t=2113)); rung 2 is meaning via an LLM.
- **Notebook 1:**
  - Builds Neo4j nodes and edges and a "blast radius" tool ([18:57](https://youtu.be/KhRjivBSwiw?t=1137) in Part 1, then live).
  - The first live run failed. On rerun it distinguished the two PostingLists.
  - A small "pyantic" agent ([44:31](https://youtu.be/KhRjivBSwiw?t=2671)) with Cypher tools; natural language to Cypher via a schema in the prompt.
  - A preview of rung 2 with Typedef's open-source "fenic" DataFrame library ([47:38](https://youtu.be/KhRjivBSwiw?t=2858)), which is auditable unlike on-the-fly LLM explanations.
- **The twist:** given graph tools alongside grep, "it ran GP anyway" ([58:49](https://youtu.be/KhRjivBSwiw?t=3529)) because of post-training reflexes. Fixes:
  - "meet the model halfway" ([61:02](https://youtu.be/KhRjivBSwiw?t=3662)): name the tool search, expect multi-keyword queries, return ripgrep-shaped output.
  - Pay off on the "first call" ([61:34](https://youtu.be/KhRjivBSwiw?t=3694)); one empty result and the agent abandons the tool.
- **Notebook 2, evals:**
  - Five retries and "30 questions" ([62:56](https://youtu.be/KhRjivBSwiw?t=3776)). Graph agent vs control agent using Pydantic file-system tools.
  - Gold answers mined from the graph are cross-referenced back to source.
  - Deterministic scoring is preferred over LLM-as-judge.
  - At k=1 they are nearly tied. Pass@k is similar, but on "pass hat K" ([67:45](https://youtu.be/KhRjivBSwiw?t=4065)) the graph agent is "twice as good" ([68:17](https://youtu.be/KhRjivBSwiw?t=4097)) and uses "3.1" times fewer tokens ([68:35](https://youtu.be/KhRjivBSwiw?t=4115)).
  - Tool-adoption eval: "34%" ([68:59](https://youtu.be/KhRjivBSwiw?t=4139)) tool usage without instructions, "72%" ([69:02](https://youtu.be/KhRjivBSwiw?t=4142)) after a prompt change.
  - An eval at 100% is too easy.
- **Honesty lesson:** he had to "redo the whole" talk ([84:02](https://youtu.be/KhRjivBSwiw?t=5042)) after finding his search tool returned wrong paths. Read traces. "Never trust your own scoreboard" ([85:06](https://youtu.be/KhRjivBSwiw?t=5106)).
- **Next steps:** Python is harder (third notebook; griffe and type checkers); call graphs via "SCIP" ([75:13](https://youtu.be/KhRjivBSwiw?t=4513)); ask meaning questions as many small questions, not one big one.

## Q&A (selected, in order)
- **Graph refresh at runtime?** Ideally a cached gold version on main, plus incremental local refresh.
- **Cost of upkeep?** Incremental reindexing; the trade-off gets more worthwhile as the codebase grows.
- **Dynamic languages?** "a third notebook" ([51:43](https://youtu.be/KhRjivBSwiw?t=3103)); it gets much harder. He doesn't recommend building your own code graph as a product.
- **Benchmarks?** "Mattermost" ([55:02](https://youtu.be/KhRjivBSwiw?t=3302)) open-source dbt project (~300–350 models) with simulated data; agents beat plain Claude Code in some categories (no numbers). On "Bird" ([56:27](https://youtu.be/KhRjivBSwiw?t=3387))/Spider: tried, but analytical text-to-SQL isn't the goal.
- **Distill the graph into files for grep?** Reasonable (LLM wiki, [71:27](https://youtu.be/KhRjivBSwiw?t=4287)), but relationships and provenance favor a graph.
- **Non-technical PRs?** Expose it via MCP plus skills.
- **Granularity?** SCIP call graphs.
- **Data catalog?** The two "coexist" ([76:17](https://youtu.be/KhRjivBSwiw?t=4577)); the catalog feeds the graph.
- **Data evals:** inject bug diffs and require root-cause fixes. Agents are "always going to cheat" ([79:25](https://youtu.be/KhRjivBSwiw?t=4765)), e.g. git-diffing against main or reading test branch names, so harden the harness. "ADE bench" ([80:11](https://youtu.be/KhRjivBSwiw?t=4811)) is named as the industry standard.
- **Cross-repo work?** Needs boundary classifiers.
- **Cursor's semantic search** is level 2.
- **Scaling:** compute matters more than storage; design for incremental indexing first.
- **Gold-set maintenance:** pin a "snapshot" ([96:44](https://youtu.be/KhRjivBSwiw?t=5804)) commit plus diff; gold stays constant.
- **Ontology / "Palunteer"** ([99:29](https://youtu.be/KhRjivBSwiw?t=5969)): yes, that's the product.
- **Comparison to "Neo4j showed"** ([100:30](https://youtu.be/KhRjivBSwiw?t=6030)): Typedef ingests beyond the catalog (Salesforce, Fivetran, Airbyte, Airflow) and routes business-user reports of a wrong dashboard to owners with a root cause.

## Architecture
```mermaid
flowchart TD
  SRC[SQL dbt Airflow BI catalog code] --> P[Deterministic parse AST grain lineage]
  SRC --> PR[Profile tables join key uniqueness]
  P --> G[Context graph refreshed per commit]
  PR --> G
  L[LLM small focused naming and summary] --> G
  G --> T[Curated tools search blast radius joins]
  T --> A[Agent]
  A --> E[Evals pass hat k and tool adoption]
  E --> T
```

## Evidence
- Self-reported evals: "35 points", "twice", "3.1", "34%" to "72%". Brandon's are on 30 questions × 5 runs on one codebase. The Mattermost benchmark details weren't shown.

## Lessons
- Determinism over guessing. Measure consistency (pass^k), not single-shot accuracy. Measure tool adoption. Shape new tools like the ones the model already knows.

## Quotes
- "Never trust your own scoreboard." ([85:06](https://youtu.be/KhRjivBSwiw?t=5106))
- "store evidence not conclusion" ([23:36](https://youtu.be/KhRjivBSwiw?t=1416))

## Our analysis: layered context for Mahdi
- **Reliable AI:** pass^k combined with a tool-adoption metric is directly reusable for software-factory evaluation. Admitting the grep result was a near-tie adds credibility.

## Key concepts (prospective pages)
[[Data context layer]] · [[Context graphs]] · [[Grain]] · [[Pass hat k]] · [[Tool adoption]] · [[Blast radius analysis]]

## Open questions
- What are the per-category results on Mattermost?

## References
- Talk: https://www.youtube.com/watch?v=KhRjivBSwiw
