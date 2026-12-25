# Section 6: Graph Data Visualization

## Q12. [Conceptual]

> **Draw in the exam?** **Strongly recommended:** node-link diagram vs adjacency matrix.

*(This question has no a, b, c in the paper. It is split into parts here to make it easier to learn.)*

### Part 1: Compare node-link diagrams and adjacency matrices for visualizing a network.

#### Ans

- **Node-link diagram:** each item is a **dot (node)** and each relationship is a **line (edge)** between dots.
- **Adjacency matrix:** a **table** where every node has one row and one column. A filled cell means that the two nodes are connected.

**The same network in both forms:**

```
   Node-link diagram            Adjacency matrix

      A ───── B                     A  B  C  D
      │     /                    A  ·  ■  ■  ·
      │   /                      B  ■  ·  ■  ·
      │ /                        C  ■  ■  ·  ■
      C ───── D                  D  ·  ·  ■  ·
```

| Point | Node-link diagram | Adjacency matrix |
|---|---|---|
| Easy to understand | Yes, very natural | Needs some practice |
| Finding paths | Easy | Difficult |
| Large, dense graphs | Lines overlap (hairball) | Works well; no lines cross |
| Small, sparse graphs | Very good | Many empty cells |
| Depends on | Layout | Row order |

#### Explanation / exam prep

- **How to read the sketch:** row A, column B is filled (■), so A and B are connected. Row A, column D is empty, so they are not.
- **Node-link** is like a road map. **Matrix** is like a distance table between cities.
- In an undirected network the matrix is the same on both sides of the diagonal.

![Node-link diagram vs adjacency matrix](../images/s6_q12_nodelink_vs_matrix.svg)

---

### Part 2: Discuss which is better for (i) finding paths between two nodes, (ii) large and dense graphs, and (iii) spotting clusters.

#### Ans

**(i) Finding paths: node-link diagram.** We can follow the lines with our eyes from one node to another. In a matrix, we must jump between rows and columns.

**(ii) Large and dense graphs: adjacency matrix.** Each connection has its own cell, so nothing overlaps. In a node-link diagram, many lines cross and create a "hairball".

**(iii) Spotting clusters: adjacency matrix with good row order.** Clusters appear as filled blocks along the diagonal. For a small graph, a node-link diagram also shows clusters well.

#### Explanation / exam prep

- **Memory trick:** **P**ath = node-link. **D**ense = matrix. **C**lusters = matrix **if the rows are ordered well**.
- For (iii), always mention the condition "with good row order". It leads into the next part.

---

### Part 3: Explain how row ordering affects what a matrix reveals.

#### Ans

The data does not change, but the **order of the rows and columns** changes the pattern we can see.

- **Random or alphabetical order:** the filled cells are scattered, so no pattern is visible.
- **Ordered by cluster:** members of the same group are placed together, so clusters appear as **dense blocks along the diagonal**.
- **Ordered by number of connections:** highly connected nodes (hubs) appear together as long filled rows.

So good ordering reveals the structure and poor ordering hides it.

#### Explanation / exam prep

**Same network, two orders:**

```
Random order             Ordered by cluster

    A  C  B  D               A  B  C  D
A   ■  ·  ■  ·           A   ■  ■  ·  ·
C   ·  ■  ·  ■           B   ■  ■  ·  ·
B   ■  ·  ■  ·           C   ·  ·  ■  ■
D   ·  ■  ·  ■           D   ·  ·  ■  ■

looks like noise         two clear groups: AB and CD
```

*(The diagonal is filled here only to make the blocks easier to see.)*

- **Easy way to think about it:** students sitting randomly in a hall vs. sitting with their friends. Only the second shows the groups.

![Effect of row ordering on an adjacency matrix](../images/s6_q12_matrix_ordering.svg)

---

## Q13. [Analytical]

> **Draw in the exam?** **Nice if you have time:** a small network with two communities.

*(This question has no a, b, c in the paper. It is split into parts here to make it easier to learn.)*

### Part 1: Explain how a force-directed layout works (attraction along edges, repulsion between nodes).

#### Ans

A force-directed layout places the nodes using a **physics-like simulation**:

1. All nodes start at **random positions**.
2. **Attraction:** each edge works like a **spring** and pulls connected nodes together.
3. **Repulsion:** all nodes push each other away, like **magnets with the same pole**, so they do not overlap.
4. The nodes move a little in each step until the forces are balanced and the layout becomes stable.

As a result, connected nodes come close together and groups become visible.

#### Explanation / exam prep

- **One line:** edges **pull**, nodes **push**, repeat until stable.
- Example algorithms: **Fruchterman–Reingold** and **ForceAtlas2** (in Gephi).

---

### Part 2: Discuss three of its limitations: non-deterministic layouts, the 'hairball' problem on large graphs, and distances that are not meaningful.

#### Ans

1. **Non-deterministic layout:** Because it starts from random positions, the same data can give a **different picture each time**. This makes comparison difficult. *Solution:* use a fixed random seed.
2. **Hairball problem:** With thousands of nodes and edges, the lines overlap and nothing is readable. *Solution:* filter the data, group nodes or use a matrix.
3. **Distances are not meaningful:** Two nodes that are close together are **not always related or similar**, and a node in the centre is not always important. *Solution:* explain this to users, and show importance with size or colour.

#### Explanation / exam prep

- Write each limitation as **problem + solution**. The solutions are extra, but they make the answer stronger.
- **Non-deterministic** = the same input can give a different output.

---

### Part 3: How can degree or betweenness centrality and community membership be encoded visually (size, color, position)?

#### Ans

| Measure | Meaning | How to show it |
|---|---|---|
| **Degree centrality** | Number of connections of a node | **Size:** more connections = bigger node |
| **Betweenness centrality** | How often a node lies on the shortest paths between others (a bridge) | **Size** or **colour intensity:** darker = more important |
| **Community membership** | The group a node belongs to | **Colour:** one colour per group. **Position:** place the same group together |

**Example:** In a social network, colour shows the community and size shows the betweenness. A large node between two colours is a person who connects two groups.

#### Explanation / exam prep

**Small sketch, if you have time:**

```
  ○──○                        □──□
  │ \│                        │ /│
  ○──○───────── ◉ ────────────□──□

 community 1    bridge      community 2
               (big node =
            high betweenness)
```

![Force-directed layout and encodings](../images/s6_q13_force_layout.svg)

- **Degree** = how many friends you have. **Betweenness** = how often others must go through you to reach someone.
- Use size for **only one** measure at a time, otherwise it is confusing.

---

## Q14. [Scenario-Based] [7 Marks: 2 + 3 + 2]

> **Draw in the exam?** **Nice if you have time** for (c): a cycle and a mule ring.

**Scenario:** The AML team of a bank has transaction data for **50,000 accounts** and **2 million transfers over six months**. They want to visually detect **circular fund flows** (money that returns to its origin through several accounts) and **rings of mule accounts**. Plotting the full network produces an **unreadable hairball**.

### a) Define the graph data model: what are the nodes and edges, and which attributes, direction and weight should be stored?

#### Ans

| Part | In this case |
|---|---|
| **Nodes** | Bank accounts (50,000) |
| **Edges** | Money transfers between accounts (2 million) |
| **Direction** | From sender to receiver |
| **Weight** | Transfer amount (BDT) |
| **Node attributes** | Account ID, type, opening date, branch, risk level, flagged status |
| **Edge attributes** | Amount, date and time, channel, transaction ID |

**Direction is necessary** to find circular flows such as A → B → C → A. **Time is also necessary**, to check that the money moved in the correct order.

#### Explanation / exam prep

- **AML** = Anti-Money Laundering. A **mule account** = an account used to receive and pass on illegal money for someone else.
- The question names five things: nodes, edges, attributes, direction, weight. Make sure all five are in your answer.
- **Opening date matters** because many mule accounts are newly opened.

---

### b) Propose strategies to reduce the hairball: filtering by amount and time window, ego networks around flagged accounts, community detection and aggregation.

#### Ans

1. **Filter by amount:** hide small everyday transfers and keep the larger or suspicious ones.
2. **Filter by time window:** show a short period, such as 3 or 7 days, because suspicious money usually moves quickly.
3. **Ego networks:** start from a **flagged account** and show only the accounts connected within 1 or 2 steps. This gives a small, readable graph.
4. **Community detection:** use an algorithm such as **Louvain** to find groups of accounts that trade closely with each other. These may be mule rings.
5. **Aggregation:** combine each community into **one large node**. The investigator sees the overview first and clicks to see the details.

So the 2 million transfers become a few small networks that can be investigated.

#### Explanation / exam prep

- **Memory order:** Filter (amount, time) → Focus (ego network) → Find groups (community) → Fold (aggregate).
- **Ego network** = one person and their direct contacts.
- **Be careful with the amount filter:** criminals may split money into many small transfers just below the reporting limit. This is called *structuring*, so those transfers should be kept.
- This part has **3 marks**, the most in Q14.

![Hairball reduction pipeline](../images/s6_q14_hairball_funnel.svg)

---

### c) Recommend visual encodings and interactions that make a cycle or a mule ring stand out to an investigator, and state one data-privacy safeguard.

#### Ans

**Visual encodings:**
- **Colour:** suspicious accounts in orange or red, everything else in grey.
- **Arrows:** show the direction of the money.
- **Line width:** a thicker line means a larger amount.
- **Numbers on lines:** show the order of the transfers (1, 2, 3...).
- **Layout:** show a cycle as a **circle**, and a mule ring as **many accounts sending to one collector**.

**Interactions:**
- Click an account to see its connections.
- Hover to see details.
- Use a time slider to replay the transfers.
- Filter by amount, date and risk.

**Privacy safeguard:** Show **masked account IDs** instead of customer names. Only authorised investigators can see the real identity, and every access is recorded.

#### Explanation / exam prep

**Small sketch, if you have time:**

```
   Cycle                          Mule ring

   A ──1──▶ B                  ●──┐
   ▲        │                  ●──┤
   4        2                  ●──┼──▶ COLLECTOR ──▶ cash-out
   │        ▼                  ●──┤
   D ◀──3── C                  ●──┘
```

![Cycle and mule ring encodings](../images/s6_q14_cycle_and_mule_ring.svg)

- **Cycle** = the money comes back to the start. **Mule ring** = many accounts send to one collector.
- The question asks for **three things**: encodings, interactions and one safeguard. Do not forget the safeguard.
