# Section 6: Graph Data Visualization

> **Unit Coverage:** Graph data model (nodes, edges, direction, weight, attributes), Node-link diagrams, Adjacency matrices, Force-directed, hierarchical & circular layouts, Centrality, Communities, Hairball problem, Tools (Gephi, Neo4j Bloom, Cytoscape, NetworkX/PyVis)

---

## Q12. [Conceptual]

**Question:** Compare node-link diagrams and adjacency matrices for visualizing a network. Discuss which is better for (i) finding paths between two nodes, (ii) large and dense graphs, and (iii) spotting clusters. Explain how row ordering affects what a matrix reveals.

### Answer

#### 1. The two representations

**Node-link diagram:** Each **node** (entity) is drawn as a **dot or circle** and each **edge** (relationship) as a **line** joining two nodes. The node positions are computed by a layout algorithm (force-directed, hierarchical, circular).

**Adjacency matrix:** An **N × N grid** in which every node appears **once as a row and once as a column**. Cell (i, j) is **filled** (or shaded by weight) if there is an edge from node i to node j. For an undirected graph the matrix is symmetric.

![Node-link diagram vs adjacency matrix](images/s6_q12_nodelink_vs_matrix.svg)

#### 2. Comparison

| Criterion | Node-link diagram | Adjacency matrix |
|-----------|-------------------|------------------|
| Intuitiveness | Very intuitive; most people understand it at once. | Needs training to read; less familiar. |
| Showing topology (paths, structure) | Excellent; the structure is visible. | Poor; paths are hidden across rows and columns. |
| Scalability (many nodes and edges) | Poor; edges cross and overlap into a **hairball**. | Good; no edge crossings, and every edge has its own cell. |
| Dense graphs | Unreadable. | Handles density well (many filled cells are fine). |
| Sparse graphs | Good. | Wastes space (mostly empty cells). |
| Edge attributes (weight) | Line width or colour; can clutter. | Cell colour intensity; clean. |
| Node labels | Can overlap. | Always readable along the row and column headers. |
| Layout dependence | Results change with the layout algorithm. | Results depend on **row ordering**. |
| Missing edges | Hard to see an absent edge. | Easy: an empty cell. |

#### 3. Which is better for each task

**(i) Finding paths between two nodes → node-link diagram.**
In a node-link diagram you can **follow the lines with your eye** from node A to node E through intermediate nodes. Studies (e.g. Ghoniem et al.) show path-finding is much harder in a matrix, where you must jump from row to column to row repeatedly. *Exception:* if the graph is huge and dense, even node-link fails, so filter first (e.g. show only the ego network of the two nodes).

**(ii) Large and dense graphs → adjacency matrix.**
In a node-link diagram, the number of edges grows roughly with N², so lines cross everywhere and form a **hairball**. A matrix has **no edge crossings**: each edge occupies its own cell, and the grid size is fixed by N. Density just means more filled cells, which is still readable. Labels also remain readable along the axes.

**(iii) Spotting clusters → adjacency matrix with good row ordering (node-link also works for small or sparse graphs).**
- In a **well-ordered matrix**, a cluster (a group of nodes densely connected to each other) appears as a **dense filled block along the diagonal**, which is easy to see and count.
- In a **node-link diagram**, a force-directed layout tends to pull clusters together visually, which works for small or medium sparse graphs. On large dense graphs, the clusters merge into the hairball.

#### 4. How row ordering affects what a matrix reveals

The **order of the rows and columns** completely changes what a matrix shows, even though the data is the same:

- **Random or alphabetical order:** the filled cells look like **scattered noise**, and no pattern is visible.
- **Ordered by community or cluster** (e.g. using community detection, hierarchical clustering or spectral ordering, and placing members of the same group next to each other): clusters appear as **dense blocks along the diagonal**.
- Other patterns appear with good ordering:
  - **Hubs** (high-degree nodes) appear as **long filled rows or columns** (sort by degree to group them).
  - **Bridges** between communities appear as **off-diagonal blocks**.
  - **Bipartite structure** shows as two off-diagonal blocks.

![Effect of row ordering on an adjacency matrix](images/s6_q12_matrix_ordering.svg)

> **Conclusion:** Row ordering in a matrix plays the same role as the layout algorithm in a node-link diagram. A bad ordering hides the structure and a good one reveals it.

---

## Q13. [Analytical]

**Question:** Explain how a force-directed layout works (attraction along edges, repulsion between nodes). Discuss three of its limitations: non-deterministic layouts, the 'hairball' problem on large graphs, and distances that are not meaningful. How can degree or betweenness centrality and community membership be encoded visually (size, color, position)?

### Answer

#### 1. How a force-directed layout works

A force-directed layout (e.g. **Fruchterman–Reingold, ForceAtlas2** in Gephi, the D3 force layout) treats the graph as a **physical system** and simulates forces until it settles:

1. **Attraction along edges (springs).** Each edge acts like a **spring** that pulls the two connected nodes **towards each other**. Connected nodes end up close together.
2. **Repulsion between all nodes (charges).** Every pair of nodes **pushes apart**, like electrically charged particles of the same sign. This stops nodes from overlapping and spreads the graph out.
3. **(Often) Gravity.** A weak pull towards the centre keeps disconnected components from drifting away.
4. **Iteration.** Starting from **random positions**, the algorithm repeatedly calculates the net force on every node and moves it slightly in that direction. The movement ("temperature") is reduced gradually, until the system reaches **equilibrium** (minimum energy) and the nodes stop moving.

**Result:** densely connected groups pull together into visible clusters, unconnected nodes spread apart, and the layout tends to be symmetric with fairly even edge lengths and fewer edge crossings.

![Force-directed layout and encodings](images/s6_q13_force_layout.svg)

#### 2. Three limitations

**(i) Non-deterministic layouts**
- Because it **starts from random positions** and finds a *local* minimum of energy, **every run can produce a different picture** of the same graph (rotated, mirrored or arranged differently).
- *Problem:* users cannot build a stable "mental map"; two analysts may see different pictures; comparing snapshots over time is difficult.
- *Mitigation:* fix the **random seed**, use initial positions from a previous run, or pin important nodes in place.

**(ii) The "hairball" problem on large graphs**
- With thousands of nodes and many edges, the layout collapses into a **dense, tangled mass of overlapping edges** (a hairball) in which no structure can be seen.
- It is also **computationally expensive**: naive repulsion is O(N²) per iteration (Barnes–Hut approximation reduces it to O(N log N)).
- *Mitigation:* filter, aggregate communities into super-nodes, use ego networks, edge bundling, or switch to an adjacency matrix.

switch to an adjacency matrix.

**(iii) Distances are not meaningful**
- The **position and distance between nodes have no exact meaning**. Two nodes drawn close are *not necessarily* similar or directly connected, and the x or y position encodes no variable.
- Users often **misread** closeness as similarity or importance, and centre position as importance.
- Long edges may simply be due to the force balance, not to "weak" relationships, and edge lengths do not represent weights unless explicitly designed to.
- *Mitigation:* tell users which visual features carry meaning (size, colour), and do not ask them to read distances.

#### 3. Encoding centrality and community membership

| Measure | What it means | Visual encoding |
|---------|---------------|-----------------|
| **Degree centrality** | Number of connections a node has (hubs). | **Node size**: bigger node means more connections. Can also scale **label size** so only big hubs are labelled. |
| **Betweenness centrality** | How often a node lies on the **shortest paths between other nodes**. High values mark **bridges and brokers** between groups. | **Node size** (if degree is not using it) or **colour intensity** (sequential scale, light to dark). Can add a **ring/border** or bold outline for the top brokers. |
| **Community membership** | The group or cluster (from a Louvain/Leiden community detection algorithm) the node belongs to. | **Node colour (categorical hue)**: one distinct colour per community, limited to ~6–8 colours. **Position**: force layout naturally groups members together, or arrange communities in separate regions. **Enclosure**: draw a light convex hull or shaded area around each community. |

**Example of a combined encoding:** In a social network, **colour = community**, **size = betweenness**. The largest nodes that sit *between* two colours are immediately visible as the people who connect different groups. Gephi, Cytoscape and NetworkX/PyVis all support mapping size and colour to computed metrics.

> **Storytelling rule:** Still highlight only what matters. Show minor communities in grey and use colour for the communities or nodes in the story.

---

## Q14. [Scenario-Based] [7 Marks: 2 + 3 + 2]

**Scenario:**
> The AML team of a bank has transaction data for **50,000 accounts** and **2 million transfers over six months**. They want to visually detect **circular fund flows** (money that returns to its origin through several accounts) and **rings of mule accounts**. Plotting the full network produces an **unreadable hairball**.

**Question:** Based on the scenario above: (a) Define the graph data model: what are the nodes and edges, and which attributes, direction and weight should be stored? (b) Propose strategies to reduce the hairball: filtering by amount and time window, ego networks around flagged accounts, community detection and aggregation. (c) Recommend visual encodings and interactions that make a cycle or a mule ring stand out to an investigator, and state one data-privacy safeguard.

### Answer

**Audience:** AML investigators. **What they must do:** quickly find and confirm suspicious **cycles** and **mule rings**, then file reports (STR/SAR). The visualization must turn 2 million edges into a few clear, investigable patterns.

#### (a) Graph data model (2 marks)

**Nodes = accounts** (50,000). *Optionally* add second node types, **customers/persons**, **devices/IPs** and **phone numbers**, linked to accounts. Shared devices or phones are a strong mule indicator. Store this in a graph database such as **Neo4j**.

**Node attributes:**
| Attribute | Purpose |
|-----------|---------|
| Account ID (pseudonymised), account type (savings, current, wallet) | Identification |
| Account open date, **account age** | New accounts are a common mule sign |
| Branch, region | Geographic grouping |
| KYC risk rating, customer segment | Prior risk |
| Flagged status / alert history | Seeds for investigation |
| Computed: in-degree, out-degree, total in/out amount, **pass-through ratio** (out ÷ in), betweenness, community ID | Analysis and encoding |

**Edges = transfers.**
- **Directed**: from **sender → receiver**. Direction is essential, because a circular flow is a **directed cycle** (A → B → C → A). Without direction, every triangle would look like a cycle.
- **Weighted** by **transfer amount** (BDT). Parallel transfers between the same pair can either be kept as a multigraph (one edge per transaction) or **aggregated** into one edge per pair per time window with **weight = total amount** and an additional **count** attribute.

**Edge attributes:**
| Attribute | Purpose |
|-----------|---------|
| **Amount** (weight), **count** of transfers | Size of flow |
| **Timestamp** | Temporal ordering; a real cycle must go forward in time (A→B before B→C before C→A) |
| Channel (mobile, ATM, branch, online), currency | Context |
| Transaction ID, reference | Audit trail |

#### (b) Strategies to reduce the hairball (3 marks)

The goal is to **never show all 2 million edges**. Instead, show only the small sub-networks that matter. Apply these steps as a pipeline:

1. **Filter by amount.** Remove small, everyday transfers (e.g. below BDT 50,000, or below a threshold suited to the account type). Laundering cycles usually move meaningful sums. Also look for **structuring** (many amounts just below the reporting limit) and keep those edges.
2. **Filter by time window.** Mule rings and cycles move money **quickly** (within hours or days). Look at **short sliding windows** (e.g. 72 hours or 7 days) and keep only edges in which money moves onward soon after arriving. A **time slider** lets investigators step through the six months.
3. **Remove "normal" high-volume nodes.** Exclude or collapse known legitimate hubs (salary accounts of big employers, utility billers, merchant settlement accounts, the bank's own GL accounts). These create huge stars that hide everything else.
4. **Ego networks around flagged accounts.** Start from accounts already **flagged** by rules or alerts. Show only their **1–2 hop neighbourhood** (accounts that sent to or received from them). The result is a small graph of tens of nodes instead of 50,000. Investigators **expand on demand** by clicking a node to add its neighbours.
5. **Algorithmic pattern detection before drawing.**
   - **Cycle detection**: run a directed-cycle search (e.g. Johnson's algorithm, or a Neo4j Cypher path query) for cycles of length 3–6 with **time-ordered edges** and similar amounts. **Only draw the detected cycles.**
   - **Strongly connected components** reduce the graph to groups in which money can circulate.
6. **Community detection and aggregation.**
   - Run **Louvain/Leiden** community detection to find densely connected groups (possible mule rings).
   - **Aggregate each community into one super-node**, sized by number of accounts and coloured by risk score, with edges between super-nodes showing total flow. This gives an **overview** of maybe 100–200 super-nodes.
   - The investigator **drills down** into a suspicious community to see individual accounts (*overview first, zoom and filter, then details on demand*, Shneiderman's mantra).
7. **Switch representation when needed.** Inside a dense community, an **adjacency matrix ordered by community** may show mule structure (many accounts sending to a few collectors) more clearly than node-link.

![Hairball reduction pipeline](images/s6_q14_hairball_funnel.svg)

#### (c) Visual encodings, interactions and a privacy safeguard (2 marks)

**Visual encodings (make the pattern stand out):**
- **Grey context, colour for the suspect pattern:** all background accounts and edges in light grey; the **detected cycle or ring in a single strong colour** (e.g. red-orange). This is the preattentive colour principle.
- **Directed arrows** on edges, so the direction of money flow is visible and a cycle visibly "loops back".
- **Edge width = amount**, so large flows are thick. A **similar width all around the loop** suggests the same money circulating.
- **Edge labels with time order** (1, 2, 3… or timestamps), so the investigator can confirm the money moved forward in time.
- **Node size = total throughput** or betweenness, which shows collector or hub mule accounts. **Node shape** by type (circle = account, square = device or phone). Shared-device links connecting many accounts strongly indicate a mule ring.
- **Node colour or border = risk** (new account, high pass-through ratio, prior alert).
- **Layout:** draw a detected cycle in a **circular layout** so it literally looks like a loop. Draw a mule ring as a **hub-and-spoke** (many feeder accounts → collector → cash-out), using a hierarchical left-to-right layout that follows the money from source to cash-out.
- **Enclosure:** a light shaded hull around a ring's members.
- An **action-title style label** on the view, e.g. "*4-account cycle returned BDT 9.5 lakh to origin within 3 days*".

![Cycle and mule ring encodings](images/s6_q14_cycle_and_mule_ring.svg)

**Interactions:**
- **Click to expand** a node's neighbours (incremental ego network). **Hover** for details (account age, KYC, amounts).
- **Time slider and animation** to replay the flow in order.
- **Filter panel** (amount, date range, channel, risk level).
- **Path highlight**: select two accounts to highlight all paths between them.
- **Pin, group and annotate** nodes, then **export the subgraph** as evidence for the case file.
- Tools: **Neo4j Bloom**, **Linkurious**, **Gephi**, **Cytoscape**, or a custom **NetworkX + PyVis** app.

**Data-privacy safeguard (one required):**
- **Pseudonymise account and customer identities** in the visualization (show hashed IDs or tokens, not names, NID or phone numbers). Only authorised investigators can **re-identify**, through role-based access control, and **every access and export is logged** in an audit trail. Data stays in the bank's secure environment, as required by data-protection regulation and banking secrecy rules.
