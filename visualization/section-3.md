# Section 3: Clutter, Cognitive Load & Gestalt Principles

> **Unit Coverage:** Storytelling with Data Ch. 3: Cognitive load, Clutter, Gestalt principles, Alignment, White space, Strategic contrast, Decluttering step by step

---

## Q5. [Conceptual]

**Question:** What is cognitive load, and how does clutter increase it? Explain the six Gestalt principles of visual perception (proximity, similarity, enclosure, closure, continuity, connection) and give one example of how each can be used in a chart or table.

### Answer

#### 1. Cognitive load

**Cognitive load** is the mental effort the audience must spend to take in and understand new information. Every time someone looks at a graph or slide, part of their limited mental processing power goes into making sense of it.

- Some of this load is useful. It goes into understanding the data and the message.
- Some of it is **extraneous**. It goes into elements that take up processing power but add no understanding.

Our goal as designers is to **reduce the extraneous cognitive load** so the audience's brainpower is spent on the message.

#### 2. How clutter increases cognitive load

**Clutter** is any visual element that takes up space but does not increase understanding. Examples are heavy borders, dark gridlines, data markers, redundant labels, too many colours, 3D effects, unnecessary decimals and diagonal text.

Clutter increases cognitive load in four ways:

1. **More to process.** Each extra element must be seen, interpreted and then dismissed by the brain.
2. **Competes for attention.** Clutter distracts from the data that matters, so the key message gets lost.
3. **Feels complicated.** A cluttered visual looks hard to read. The audience may stop paying attention altogether, which means a lost opportunity to communicate.
4. **Poor data-ink ratio.** Ink spent on non-data elements dilutes the data itself (Tufte's data-ink idea).

> **Key point:** Every element should earn its place on the page. If it does not add information, remove it or push it to the background.

#### 3. Gestalt principles of visual perception

Gestalt principles explain how people naturally perceive **order and grouping** in what they see. We can use them to decide what is clutter and what helps understanding.

| # | Principle | Meaning | Example in a chart or table |
|---|-----------|---------|-----------------------------|
| 1 | **Proximity** | Objects placed physically close together are seen as belonging to one group. | In a **table**, use spacing (not borders) so that the reader groups columns, e.g. leave a larger gap between "2024" and "2025" column groups. In a chart, put a data label right next to its bar or line end. |
| 2 | **Similarity** | Objects of similar colour, shape, size or orientation are seen as related. | Colour the **text label the same colour as its line**, so the eye links them without a legend. In a table, colour all "Above target" numbers the same blue. |
| 3 | **Enclosure** | Objects enclosed together (by a box or shaded area) are seen as one group. | Put a **light grey shaded rectangle behind the forecast period** of a line chart to separate forecast from actual values. |
| 4 | **Closure** | People like things to be simple and fit known shapes. When parts are missing, the eye fills in the gaps and sees a whole. | **Remove the chart border and background shading.** The chart still looks like a single unit because the eye "closes" the shape. |
| 5 | **Continuity** | The eye looks for the smoothest path and creates continuity even where none is drawn. | **Remove the y-axis line.** The left-aligned bars and labels still form a clear vertical edge, so the axis line is unnecessary. |
| 6 | **Connection** | Objects that are physically connected (by a line) are seen as a group. Connection is stronger than similarity and proximity. | A **line graph** connects data points so we see the trend. In a **slopegraph**, the line joining the 2015 and 2025 values shows the change for each category. |

![Six Gestalt principles](images/s3_q5_gestalt.svg)

#### Related design tools (also from Ch. 3)

- **Alignment:** Left-align text and titles to create clean lines and a sense of order. Avoid centred or diagonal text.
- **White space:** Leave empty space on purpose. Space around the data makes it stand out. Do not fill every gap.
- **Strategic contrast:** Contrast tells the audience where to look. If everything is bold or bright, nothing stands out.

---

## Q6. [Scenario-Based] [7 Marks: 3 + 2 + 2]

**Scenario:**
> A bank branch manager shares a default Excel line chart titled **'Chart 1'** showing monthly loan disbursement for **5 branches**. It has a dark border, heavy gridlines, data markers on every point, a legend on the right, diagonal month labels, a different bright color for each branch, and values on the y-axis with two decimal places.

**Question:** Based on the scenario above: (a) List, in order, the decluttering steps you would apply, and explain why each one reduces cognitive load. (b) Explain which Gestalt principles justify removing the legend and labelling the lines directly. (c) Sketch the redesigned chart with an action title that states the key takeaway.

### Answer

**Audience and Big Idea:** The audience is senior bank management. The one thing they must know is which branch's loan disbursement is out of line with the others. For this answer we assume that **Branch C's disbursement has fallen sharply since July while the other four branches are stable.**

#### (a) Decluttering steps, in order (3 marks)

| Step | Action | Why it reduces cognitive load (principle) |
|------|--------|-------------------------------------------|
| 1 | **Remove the dark chart border.** | A border is not data. The eye already sees the chart as one unit (**closure**). Removing it means one less element to process. |
| 2 | **Remove or lighten the gridlines.** Delete them, or make them thin and light grey. | Heavy gridlines compete with the data lines. When they are light or gone, the data lines become the strongest element (**strategic contrast**, better data-ink ratio). |
| 3 | **Remove the data markers on every point.** | Markers on all 12 × 5 = 60 points add visual noise. A line already shows the trend (**connection**). Keep a marker only where you want emphasis, e.g. the latest value. |
| 4 | **Clean up the axis labels.** Change the y-axis from "1,250,000.00" to "1.25" with the axis title "BDT crore", or round to whole numbers. Change diagonal month labels to horizontal short labels (Jan, Feb…). | Unnecessary decimals add digits without adding meaning. Diagonal text is slow and hard to read; horizontal text reads naturally (**alignment**). |
| 5 | **Remove the legend and label each line directly** at its right end, in the line's colour. | The reader no longer has to look back and forth between legend and lines to decode colours (**proximity + similarity**, see part b). |
| 6 | **Replace the 5 bright colours with grey plus one accent colour.** Make the four normal branches grey and the branch with the story (Branch C) in one strong colour, e.g. orange or blue. | Five bright colours all shout at once, so nothing stands out. Grey pushes context into the background and colour draws the eye to the message (**preattentive attribute: colour**). |
| 7 | **Replace "Chart 1" with an action title**, left-aligned at top-left. Add a short annotation at the point where Branch C drops. | "Chart 1" tells nothing. An action title states the takeaway so the audience knows what to look for before reading the data. Top-left is where the eye lands first. |
| 8 | **Use white space and left-alignment.** Align title, axis title and chart edge on the left. | Clean alignment and free space make the visual look ordered and easy, so the audience is more willing to engage. |

#### (b) Gestalt principles that justify direct labelling (2 marks)

1. **Proximity.** A label placed **right next to the end of its line** is seen as belonging to that line. With a legend on the right, the reader must hold the colour key in memory and keep scanning back and forth between legend and lines. That back-and-forth is extraneous cognitive load. Direct labels remove it.
2. **Similarity.** Writing each label **in the same colour as its line** links label and line instantly. For the highlighted branch, the label, the line and the annotation all share the accent colour, so the eye groups them together.
3. **(Supporting) Connection and continuity.** The line itself carries the eye smoothly to its label at the end, so the label reads as a continuation of the line.

> **Result:** The legend becomes redundant. Removing it frees space and lowers cognitive load, and the reader reads the chart in one pass.

#### (c) Redesigned chart sketch (2 marks)

**Before (original default Excel chart):**

![Before: cluttered default Excel chart](images/s3_q6_before.svg)

**After (redesigned):**

![After: decluttered chart with action title](images/s3_q6_after.svg)

**What changed:**
- ✗ **Removed:** border, gridlines, markers, legend, decimals, "Chart 1"
- ◐ **Pushed back (grey):** Branches A, B, D, E; axes; axis labels
- ● **Highlighted (orange):** Branch C line, its direct label, annotation, final value marker

**Action title:** *"Branch C loan disbursement has fallen 40% since July, while the other four branches stayed steady."* It states the takeaway, not the topic.

**Principles used:** closure (no border), continuity (no axis line needed), proximity and similarity (direct labels), preattentive colour (grey plus one accent), alignment and white space.
