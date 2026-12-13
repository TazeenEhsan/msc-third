# Section 4: Focusing Your Audience's Attention

> **Unit Coverage:** Storytelling with Data Ch. 4: Preattentive attributes, Size, Color, Position on page, 'Where are your eyes drawn?' test, Color use

---

## Q7. [Conceptual]

**Question:** What are preattentive attributes? List at least six and explain how they can create a visual hierarchy in a graph and in text. Why does 'highlighting everything' result in highlighting nothing? Explain the 'Where are your eyes drawn?' test.

### Answer

#### 1. What are preattentive attributes?

**Preattentive attributes** are visual properties that our brain processes **very quickly (within a fraction of a second) and without conscious effort**, before we pay deliberate attention. This happens through our *iconic memory*, the short-term visual memory that registers what we see.

Because they are noticed automatically, preattentive attributes let the designer **tell the audience where to look** and in what order.

> **Example:** In a block of random digits, finding every "3" is slow. If all the 3s are coloured dark and the rest light grey, you spot them instantly. Colour intensity is preattentive.

#### 2. Preattentive attributes (at least six)

Storytelling with Data groups them into **form, colour and spatial position**:

| Category | Attribute | Example use |
|----------|-----------|-------------|
| Form | **Orientation** | A tilted mark among upright ones stands out. |
| Form | **Shape** | A star marker among circles marks a special point. |
| Form | **Line length** | Bar length makes values easy to compare. |
| Form | **Line width** | A thicker line for the main series. |
| Form | **Size** | Larger text or a bigger marker means more important. |
| Form | **Curvature** | A curved shape among straight ones. |
| Form | **Added marks** | An underline, box or arrow next to an item. |
| Form | **Enclosure** | A shaded box around important items. |
| Colour | **Hue** | One orange bar among grey bars. |
| Colour | **Intensity** | Dark versus light shade of the same colour. |
| Position | **Spatial position** | Top-left is seen first; the most important item goes there. |
| Position | **Motion** | Animation or blinking (use sparingly). |

![Preattentive attributes](images/s4_q7_preattentive.svg)

#### 3. Creating a visual hierarchy

A **visual hierarchy** guides the audience through information in a planned order: first the most important thing, then supporting detail, then context.

**In text:**
- **Bold, colour or larger size** for the one key phrase. *Example:* in a paragraph, make only "**sales fell 20%**" bold and coloured so it is read first.
- **Size and position** for headings: the main title is largest and top-left, sub-points are smaller.
- Grey for less important supporting text such as footnotes and data sources.

**In a graph:**
- **Colour:** make the series of interest a strong colour and everything else grey.
- **Line width:** a thicker line for the focus series.
- **Size and added marks:** a bigger marker and a data label on the key point only.
- **Position:** the action title at top-left. In a bar chart, sort bars so the key one comes first.
- **Enclosure:** shade the period that matters.

> **Main idea:** Push everything that is context to the background (grey, thin, small) and bring the message to the foreground (colour, bold, large).

#### 4. Why "highlighting everything" highlights nothing

Preattentive attributes work through **contrast**. Something stands out only because it is **different from what surrounds it**.

- If every bar is a different bright colour, or every word is bold, there is no contrast and nothing is different.
- The audience cannot tell what is important, so they must work through everything themselves. Cognitive load goes up and the message is lost.
- Emphasis also loses its value with overuse. If you highlight ten things, the audience learns to ignore the highlighting.

> **Rule:** Use emphasis **sparingly**: one or two highlights per visual.

#### 5. The "Where are your eyes drawn?" test

This is a simple self-check for any visual:

1. Create the visual.
2. **Close your eyes** (or look away) for a moment.
3. **Open them and notice where your eyes land first** on the page, and where they go next.
4. Ask: *Is that where I want my audience to look? Is it the main message?*

- If your eyes land on the right thing, the emphasis is working.
- If they land on something unimportant (a bright legend, a dark gridline, a logo), redesign by reducing that element and strengthening the key one.
- It is best to **ask a colleague** to do the test, because you already know the story and are biased.

This test checks that the **emphasis lands where the presenter intends**.

---

## Q8. [Scenario-Based] [7 Marks: 2 + 2 + 3]

**Scenario:**
> A hospital dashboard shows monthly bed occupancy (%) for **12 wards** as 12 lines, each in a different bright color. Management only needs to see that **two wards, ICU and Pediatrics, have stayed above 95% capacity for the last four months.**

**Question:** Based on the scenario above: (a) Redesign the chart so that attention goes immediately to ICU and Pediatrics; explain your use of grey, color and a 95% reference line. (b) Explain the rules for using color: sparingly, consistently, with meaning, and accessibly for colorblind viewers. (c) Describe how you would build the chart step by step in a live presentation to guide the audience, and how you would adapt it for a printed report.

### Answer

**Audience:** Hospital management. **Big Idea:** *"ICU and Pediatrics have been above 95% occupancy for four straight months, so we must add capacity or redistribute patients before they overflow."*

#### (a) Redesign the chart (2 marks)

**Design decisions:**

1. **Grey for the 10 other wards.** All other ward lines are drawn **thin and light grey**. They stay on the chart as **context** (to show the two wards are unusual), but they move to the background and do not compete for attention.
2. **Colour only for ICU and Pediatrics.** These two lines are drawn **thicker** and in **one strong colour each** (e.g. dark orange for ICU and dark blue for Pediatrics, a colourblind-safe pair). Colour is a preattentive attribute, so the eye goes to them immediately.
3. **A 95% reference line.** A **thin dashed line at 95%**, labelled *"95% safe-capacity limit"*. It gives the audience a benchmark, so they see at once that the two coloured lines stay *above* the limit. Without it, they would have to read the axis and compare numbers.
4. **Shading (enclosure) for the last four months** as a light background box, to show the period of concern.
5. **Direct labels** at the end of the ICU and Pediatrics lines, in the same colour, with the latest value (e.g. "ICU 98%"). **No legend.** Optionally one grey label: "10 other wards".
6. **Action title** at top-left stating the takeaway.

**Before (12 bright colours, legend, gridlines):**

![Before: 12 rainbow lines](images/s4_q8_before.svg)

**After (grey context, two highlighted wards, 95% reference line):**

![After: ICU and Pediatrics highlighted](images/s4_q8_after.svg)

#### (b) Rules for using colour (2 marks)

1. **Use colour sparingly.** Colour is the strongest preattentive attribute. If 12 colours are used, nothing stands out. Use **grey for everything** and add colour **only where you want the audience to look**, ideally one or two colours per chart.
2. **Use colour consistently.** Once ICU is orange, it must be **orange on every chart and slide** of the dashboard or presentation. Changing colours forces the audience to re-learn the meaning. Also, do not use the same colour for different meanings (e.g. red for "ICU" on one chart and red for "loss" on another).
3. **Use colour with meaning.** Colour should **carry information**, not decoration. Think about the meanings people already attach to colours: red often means bad, danger or over limit; green means good; blue is neutral. Brand colours can be used, but meaning matters more. Here a warm alert colour for the overloaded wards fits the message.
4. **Make colour accessible to colourblind viewers.** About 8% of men and 0.5% of women have colour-vision deficiency, most often **red–green**.
   - **Avoid red versus green** as the only way to separate two things. **Blue and orange** is a safe pair.
   - **Do not rely on colour alone.** Add a second cue: **direct labels, line thickness, dashed versus solid lines, or markers**.
   - Keep strong **contrast in brightness**, so the chart still works in greyscale.
   - Check with a colourblind simulator.

#### (c) Building the chart in a live presentation, and the printed version (3 marks)

**Live presentation: build the chart step by step (progressive reveal).** The presenter controls where the audience looks by showing one layer at a time and talking through it:

| Step | What appears on screen | What the presenter says |
|------|------------------------|-------------------------|
| 1 | **Empty axes only:** x = months, y = occupancy %. | "This shows monthly bed occupancy for our 12 wards over the past year." *(Audience learns how to read the chart.)* |
| 2 | **The 95% reference line.** | "This dashed line is our 95% safe-capacity limit. Above it, we cannot accept emergency admissions." |
| 3 | **All 12 wards in grey.** | "Most wards sit comfortably between 60% and 85%." |
| 4 | **ICU highlighted in orange** (the others stay grey). | "But look at ICU. Since September it has stayed above 95%, reaching 98% last month." |
| 5 | **Pediatrics highlighted in blue**, plus shading of the last four months. | "Pediatrics shows the same pattern, at 96%. Both have been over the limit for four straight months." |
| 6 | **Action title and the ask.** | "So we recommend adding 10 ICU beds and moving overflow cases. We need your approval today." |

![Building the chart step by step](images/s4_q8_build.svg)

**Why this works:** the audience never sees a confusing full chart. Each new element appears at the moment it is discussed, so attention follows the spoken story. Animation (motion) is used only to reveal, never as decoration.

**Printed report adaptation:** A printed page has **no presenter and no animation**, so the chart must **explain itself**:
- Show the **final complete chart** in one view (all layers).
- The **action title must carry the whole message**, since nobody is speaking.
- Add **written annotations directly on the chart** to replace what the presenter would have said, e.g. "ICU: above 95% since Sep, peak 98% in Dec" and "95% = safe-capacity limit".
- Include a short **text note** next to the chart with the recommendation or ask.
- Make sure it **prints well in greyscale**: use different line styles (solid vs dashed) and strong contrast in brightness, and keep **direct labels** so nothing depends on colour alone.
- Add the **data source and the definition of occupancy** as a small grey footnote.

> **Summary:** For live delivery the presenter is the narrator and the chart is built up step by step. For print, the chart and its annotations must do all the talking.
