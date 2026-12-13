# Section 6: Graph Data Visualization (Short)

## Q12. [Conceptual]

**Question:** Compare node-link diagrams and adjacency matrices for visualizing a network. Discuss which is better for (i) finding paths between two nodes, (ii) large and dense graphs, and (iii) spotting clusters. Explain how row ordering affects what a matrix reveals.

### Answer

- **Node-link diagram:** nodes are dots and edges are lines. Intuitive and good for structure, but turns into a hairball when large or dense.
- **Adjacency matrix:** an N×N grid; a filled cell (i, j) means an edge. No edge crossings and it scales well, but it is less intuitive.

![Node-link vs matrix](../images/s6_q12_nodelink_vs_matrix.svg)

| Task | Better | Why |
|------|--------|-----|
| (i) Path between two nodes | **Node-link** | You can follow the lines; in a matrix you jump between rows and columns |
| (ii) Large, dense graphs | **Matrix** | No crossings; each edge has its own cell; labels stay readable |
| (iii) Clusters | **Matrix (well ordered)**; node-link for small or sparse graphs | Clusters appear as dense blocks on the diagonal |

**Row ordering:** random order looks like noise. Ordering by community or clustering shows **diagonal blocks (clusters)**, hubs (full rows) and bridges (off-diagonal cells). Ordering plays the same role as the layout in a node-link diagram.

![Matrix ordering](../images/s6_q12_matrix_ordering.svg)

---

## Q13. [Analytical]

**Question:** Explain how a force-directed layout works (attraction along edges, repulsion between nodes). Discuss three of its limitations: non-deterministic layouts, the 'hairball' problem on large graphs, and distances that are not meaningful. How can degree or betweenness centrality and community membership be encoded visually (size, color, position)?

### Answer

**How it works:** edges act like **springs** (connected nodes attract) and all nodes **repel** like charges. Starting from random positions, the algorithm moves nodes iteratively until it reaches equilibrium. Clusters pull together.

**Limitations**
1. **Non-deterministic:** a random start gives a different picture each run. Fix: set a seed or pin nodes.
2. **Hairball:** large graphs become a tangled mass, and the computation is costly (O(N²)). Fix: filter, aggregate, use ego networks or a matrix.
3. **Distances are not meaningful:** closeness or position is not an exact measure of similarity, but users misread it.

**Encodings**
- **Degree** → node size.
- **Betweenness** (bridges or brokers) → size or colour intensity, plus an outline.
- **Community** → categorical colour; the layout groups members by position; a hull (enclosure) can surround each group.

![Force layout](../images/s6_q13_force_layout.svg)

---

## Q14. [Scenario-Based] [7 Marks: 2 + 3 + 2]

**Scenario:**
> The AML team of a bank has transaction data for **50,000 accounts** and **2 million transfers over six months**. They want to visually detect **circular fund flows** (money that returns to its origin through several accounts) and **rings of mule accounts**. Plotting the full network produces an **unreadable hairball**.

**Question:** (a) Define the graph data model: what are the nodes and edges, and which attributes, direction and weight should be stored? (b) Propose strategies to reduce the hairball: filtering by amount and time window, ego networks around flagged accounts, community detection and aggregation. (c) Recommend visual encodings and interactions that make a cycle or a mule ring stand out to an investigator, and state one data-privacy safeguard.

### Answer

**Audience:** AML investigators who must find and confirm cycles and mule rings quickly.

**(a) Graph model**
- **Nodes = accounts** (optionally also devices and phones). Attributes: ID (pseudonymised), type, **account age**, branch, KYC risk, flag status, in/out totals.
- **Edges = transfers**, **directed** (sender → receiver; a cycle is a directed loop), **weighted by amount**. Attributes: **timestamp** (a cycle must move forward in time), channel, count.

**(b) Reducing the hairball**
1. **Filter by amount** (keep large or structured transfers).
2. **Filter by time window** (72h or 7 days; fast pass-through) with a time slider.
3. **Remove legitimate hubs** (salary, billers, merchants).
4. **Ego networks:** 1–2 hops around flagged accounts, expanded on demand.
5. **Detect cycles** algorithmically and draw only those.
6. **Community detection (Louvain)**, aggregated into super-nodes; drill down into suspicious ones (overview → zoom → details).

![Hairball funnel](../images/s6_q14_hairball_funnel.svg)

**(c) Encodings, interactions and privacy**
- **Encodings:** grey background with the **suspect cycle or ring in orange**; **arrows** for direction; **width = amount**; **time-order labels**; node size = throughput; squares = shared devices; circular layout for a cycle, hub-and-spoke for a mule ring.
- **Interactions:** click to expand neighbours, hover for details, time slider, filters, path highlight, export the subgraph as evidence.
- **Privacy:** **pseudonymise IDs** (no names, NID or phone numbers); role-based re-identification; audit log of every access.

![Cycle and mule ring](../images/s6_q14_cycle_and_mule_ring.svg)
