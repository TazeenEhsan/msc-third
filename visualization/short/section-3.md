# Section 3: Clutter, Cognitive Load & Gestalt Principles (Short)

## Q5. [Conceptual]

**Question:** What is cognitive load, and how does clutter increase it? Explain the six Gestalt principles of visual perception (proximity, similarity, enclosure, closure, continuity, connection) and give one example of how each can be used in a chart or table.

### Answer

**Cognitive load** is the mental effort the audience spends to understand information. We want to cut the *extraneous* load, the effort wasted on things that add no meaning.

**Clutter** means visual elements that take space but add no understanding: borders, heavy gridlines, markers, extra decimals, 3D, too many colours. Clutter raises cognitive load because every element must be processed, it competes with the message, and it makes the visual look complicated, so the audience may stop paying attention.

**Gestalt principles** (how we see order and groups):

| Principle | Meaning | Example |
|-----------|---------|---------|
| **Proximity** | Close objects = a group | Use spacing (not borders) to group table columns; put labels next to the data |
| **Similarity** | Same colour or shape = related | Colour a line's label in the same colour as the line |
| **Enclosure** | Enclosed objects = a group | Shade the forecast period of a line chart |
| **Closure** | The eye completes incomplete shapes | Remove the chart border; the chart still looks whole |
| **Continuity** | The eye follows the smoothest path | Remove the y-axis line; the aligned bars form the edge |
| **Connection** | Linked objects = a group (strongest) | Line graphs and slopegraphs connect points to show change |

![Gestalt principles](../images/s3_q5_gestalt.svg)

---

## Q6. [Scenario-Based] [7 Marks: 3 + 2 + 2]

**Scenario:**
> A bank branch manager shares a default Excel line chart titled **'Chart 1'** showing monthly loan disbursement for **5 branches**. It has a dark border, heavy gridlines, data markers on every point, a legend on the right, diagonal month labels, a different bright color for each branch, and values on the y-axis with two decimal places.

**Question:** (a) List, in order, the decluttering steps you would apply, and explain why each one reduces cognitive load. (b) Explain which Gestalt principles justify removing the legend and labelling the lines directly. (c) Sketch the redesigned chart with an action title that states the key takeaway.

### Answer

**Audience:** bank management. **Big Idea (assumed):** Branch C's disbursement has fallen since July while the others are stable.

**(a) Decluttering steps**
1. **Remove the border.** It is not data; closure makes the chart look whole without it.
2. **Remove or lighten the gridlines.** Then the data lines stand out (contrast).
3. **Remove the markers.** 60 markers are noise; the line already shows the trend (connection).
4. **Clean up the axes.** Use "1.25" with the unit "BDT crore" instead of "1,250,000.00", and horizontal month labels instead of diagonal ones, because they are faster to read.
5. **Remove the legend and label the lines directly.** No back-and-forth between legend and lines.
6. **Use grey plus one accent colour.** Five bright colours compete; colour only Branch C.
7. **Write an action title** at top-left, plus an annotation, so the takeaway comes first.
8. **Align to the left and use white space** for an ordered, easy look.

**(b) Gestalt principles behind direct labels**
- **Proximity:** a label next to the line end is read as part of that line, so no legend lookup is needed.
- **Similarity:** a label in the same colour as its line links them instantly.
- Result: less memory load and fewer eye jumps, so the legend is redundant.

**(c) Sketch**

| Before | After |
|--------|-------|
| ![Before](../images/s3_q6_before.svg) | ![After](../images/s3_q6_after.svg) |

**Action title:** *"Branch C loan disbursement has fallen 40% since July, while the other four branches stayed steady."*
**Removed:** border, gridlines, markers, legend, decimals. **Grey:** A, B, D, E. **Orange:** Branch C, its label and annotation.
