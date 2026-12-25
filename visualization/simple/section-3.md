# Section 3: Clutter, Cognitive Load & Gestalt Principles

## Q5. [Conceptual]

> **Draw in the exam?** **Nice if you have time:** tiny Gestalt icons.

*(This question has no a, b, c in the paper. It is split into parts here to make it easier to learn.)*

### Part 1: What is cognitive load, and how does clutter increase it?

#### Ans

**Cognitive load** is the **mental effort** needed to understand information. People have limited mental energy, so a good chart should be easy to understand.

**Clutter** is anything in a chart that takes up space but does **not** help understanding. Examples are heavy borders, dark gridlines, 3D effects, too many colours and unnecessary decimals.

**Clutter increases cognitive load because:**
1. The brain has to process extra elements.
2. It takes attention away from the important data.
3. It makes the chart look difficult, so the audience may stop reading.

So we should remove everything that does not add meaning.

#### Explanation / exam prep

- **Easy way to think about it:** finding a pen on a clean desk is quick. On a messy desk it takes effort. Clutter is the mess.
- One line to remember: **"Every element must earn its place."**

---

### Part 2: Explain the six Gestalt principles of visual perception (proximity, similarity, enclosure, closure, continuity, connection) and give one example of how each can be used in a chart or table.

#### Ans

**Gestalt principles** explain how people naturally see **groups and order** in visual objects.

| Principle | Meaning | Example in a chart or table |
|---|---|---|
| **Proximity** | Things that are **close** look like one group | Put a label next to its line |
| **Similarity** | Things that **look the same** (colour, shape, size) seem related | Give a label the same colour as its line |
| **Enclosure** | Things **inside one box or shaded area** look like a group | Shade the forecast part of a line chart |
| **Closure** | The eye **completes missing parts** of a shape | Remove the chart border; it still looks like one chart |
| **Continuity** | The eye **follows a smooth path** | Remove the y-axis line; the bars still look aligned |
| **Connection** | Things **joined by a line** look related | A line graph joins the points to show a trend |

#### Explanation / exam prep

**Tiny icons, if you have time:**

```
Proximity     ●●  ●●  ●●         close dots look like pairs
Similarity    ● ● ○ ○ ● ●        same style looks like a group
Enclosure     [● ●]  ● ●         a box makes a group
Closure       (  )               the eye sees a full circle
Continuity    ─ ─ ─ ─ ─          the eye sees one line
Connection    ●──●   ●──●        joined dots are a pair
```

![Six Gestalt principles](../images/s3_q5_gestalt.svg)

- **Memory trick:** **P-S-E-C-C-C** = **P**roximity, **S**imilarity, **E**nclosure, **C**losure, **C**ontinuity, **C**onnection.
- **Do not confuse:** enclosure = we **add** a box. Closure = we **remove** a border and the eye completes it.
- The question asks for **one example for each**, so do not skip the example column.

---

## Q6. [Scenario-Based] [7 Marks: 3 + 2 + 2]

> **Draw in the exam?** **Must draw** for (c). The question says "sketch".

**Scenario:** A bank branch manager shares a default Excel line chart titled **'Chart 1'** showing monthly loan disbursement for **5 branches**. It has a dark border, heavy gridlines, data markers on every point, a legend on the right, diagonal month labels, a different bright color for each branch, and values on the y-axis with two decimal places.

### a) List, in order, the decluttering steps you would apply, and explain why each one reduces cognitive load.

#### Ans

| Step | What to do | Why it reduces cognitive load |
|---|---|---|
| 1 | Remove the dark **border** | It is not data; the chart still looks complete without it |
| 2 | Remove or lighten the **gridlines** | The data lines become easier to see |
| 3 | Remove the **data markers** | 60 extra points disappear; the line already shows the trend |
| 4 | Clean the **axis labels**: no unnecessary decimals, horizontal month names | Shorter numbers and straight text are faster to read |
| 5 | Remove the **legend** and label the lines directly | The reader does not look back and forth |
| 6 | Use **grey** for most lines and **one bright colour** for the important branch | The eye goes directly to the key line |
| 7 | Replace "Chart 1" with an **action title** | The reader understands the main message at once |

#### Explanation / exam prep

- **Memory order:** Border → Gridlines → Markers → Axis labels → Legend → Colour → Title. The first five clean the chart. The last two focus it.
- Every step needs its **why**, because the question asks for it.
- **60 points** = 12 months × 5 branches.
- Every problem in the scenario should appear in your list. Tick them off as you write.

---

### b) Explain which Gestalt principles justify removing the legend and labelling the lines directly.

#### Ans

1. **Proximity:** A label placed **next to the end of its line** is seen as part of that line. The reader does not need to search in a legend.
2. **Similarity:** When the label has the **same colour as its line**, the eye connects them immediately.

With a legend, the reader must remember each colour and look back and forth. Direct labels remove this extra work, so the legend is no longer needed.

#### Explanation / exam prep

- **Easy way to think about it:** a legend is like a dictionary at the end of a book. A direct label is the meaning written beside the word.
- **Extra point:** **continuity** also helps, because the eye follows the line and arrives at its label.

---

### c) Sketch the redesigned chart with an action title that states the key takeaway.

#### Ans

*(Assumption: Branch C has fallen sharply since July and the other four branches are stable.)*

```
Branch C loan disbursement has fallen 40% since July,
while the other four branches stayed steady

BDT crore
1.5 │ ───────────────────────────────  Branch A   (grey)
    │ ───────────────────────────────  Branch B   (grey)
1.0 │ ━━━━━━━━━━━━━━━━━━┓
    │ ──────────────────╂────────────  Branch D   (grey)
    │ ──────────────────╂────────────  Branch E   (grey)
0.5 │                   ┗━━━━━━━━━━━●  Branch C 0.60  (ORANGE, thick)
    │                   ↑ July: new loan approval policy
    └─────────────────────────────────
      Jan  Mar  May  Jul  Sep  Nov
```

**Changes made:** no border, gridlines, markers or legend; horizontal month labels; direct labels; grey for four branches and orange for Branch C; an action title at the top-left.

#### Explanation / exam prep

**How to draw it by hand:** use a **pencil or thin pen** for the grey lines and a **thick or coloured pen** for Branch C. Draw Branch C sloping down after July.

**Before:**

![Before: cluttered default Excel chart](../images/s3_q6_before.svg)

**After:**

![After: decluttered chart with action title](../images/s3_q6_after.svg)

- The scenario gives **no real numbers**, so write your assumption first. Any reasonable takeaway is fine.
- **Action title** = says what happened. "Monthly loan disbursement" is only a topic, not an action title.
