# Section 7: Agentic AI Skills for Dashboards & Data Visualization

## Q15. [Conceptual]

> **Draw in the exam?** **Skip.** Text and a table are enough.

*(This question has no a, b, c in the paper. It is split into parts here to make it easier to learn.)*

### Part 1: What is an agent 'skill' for data visualization?

#### Ans

An agent **skill** is a **reusable package of instructions, reference files and scripts** that an AI agent loads when it needs to do a specific task. A data visualization skill tells the agent which chart to use, which colours to use, how to write titles and how to check the final chart.

#### Explanation / exam prep

- **Easy way to think about it:** a skill is like a **training manual for a new employee**. You write the rules once, and the employee follows them every time.

---

### Part 2: Explain how packaging Storytelling with Data principles, a brand color palette, chart-selection rules and a validation script into a reusable skill makes AI-generated charts more consistent than ad-hoc prompting.

#### Ans

With **ad-hoc prompting**, every user writes a different prompt, so the charts look different each time. With a **skill**, the agent follows the same rules every time.

| Part of the skill | How it improves consistency |
|---|---|
| **Storytelling with Data principles** | Every chart is clean and has an action title and clear focus |
| **Brand colour palette** | Every chart uses the same approved colours |
| **Chart-selection rules** | The same type of data gets the same type of chart, e.g. time → line chart |
| **Validation script** | Errors such as a bar axis not starting at zero are found before delivery |

The skill can also be shared with the whole team and improved over time.

#### Explanation / exam prep

- **Ad-hoc** = made each time, without fixed rules.
- The question names **four things** in the package. Explain each one, as in the table.
- **Example:** ten people ask "make a sales chart". Without a skill you get ten styles. With a skill you get one style.

---

### Part 3: What are the typical components of a skill and why are they loaded only when relevant?

#### Ans

**Components:**
1. **Instruction file (`SKILL.md`):** the skill name, when to use it, and the main rules.
2. **Reference files:** colour palette, chart guide and metric definitions.
3. **Scripts:** code that creates or checks the charts.
4. **Assets (optional):** logos, fonts and examples.

**Why they are loaded only when relevant:** An AI model can process only a limited amount of text at one time (its **context window**). Loading every skill would:
- fill the context window,
- increase cost and time,
- confuse the model with unrelated rules.

So the agent first sees only the **name and description** of each skill. It opens the full instructions only when the task matches, and it opens the reference files or scripts only when a step needs them. This is called **progressive disclosure**.

#### Explanation / exam prep

- **Easy way to think about it:** a library. You read the titles on the shelf, take one book and open only the chapter you need.
- **Three levels to remember:** description → instructions → files and scripts.

![Progressive disclosure of a skill](../images/s7_q15_progressive_disclosure.svg)

---

## Q16. [Scenario-Based] [7 Marks: 2 + 2 + 3]

> **Draw in the exam?** **Nice if you have time** for (a): the pipeline as boxes and arrows.

**Scenario:** A **Sales Director** types into an AI assistant: *'Show me region-wise revenue this year vs last year and tell me which region is falling behind.'* The agent connects to the company data warehouse through an **MCP server**, writes **SQL**, builds a **chart** and writes a short **commentary**.

### a) Describe the agent's workflow step by step: understanding intent, discovering the schema, generating and running SQL, choosing the chart, rendering and writing the narrative.

#### Ans

1. **Understand intent:** The agent finds what is needed: **revenue**, by **region**, **this year vs last year**, and which region is **falling behind**.
2. **Discover the schema:** Through the MCP server, it finds the correct tables and columns, such as sales, date, amount and region.
3. **Generate and run SQL:** It writes a query to calculate the revenue of each region for the same period in both years. It checks the query and runs it with read-only access.
4. **Choose the chart:** A **sorted horizontal bar chart** of the percentage change is suitable, because it clearly shows the weakest region.
5. **Render the chart:** It creates the chart with an action title, direct labels, grey bars and one highlighted region.
6. **Write the narrative:** It writes a short explanation, for example: "North is the only region behind last year, with revenue down 12%."

#### Explanation / exam prep

**Pipeline, if you have time:**

```
Question ─▶ Intent ─▶ Schema (MCP) ─▶ SQL ─▶ Chart ─▶ Narrative ─▶ Director
                                       │        │
                                     check    check
```

![NL to SQL to chart pipeline with guardrails](../images/s7_q16_agent_pipeline.svg)

- **MCP server** = a safe connector between the AI agent and the data. **Schema** = the list of tables and columns.
- **Same period matters:** if this year is not finished, compare Jan–Nov with Jan–Nov, not with the full last year.
- The "North, 12%" result is an assumed example:

![Region revenue change chart](../images/s7_q16_region_chart.svg)

---

### b) Identify three risks: wrong joins or aggregation producing wrong numbers, a misleading chart (e.g., a truncated axis or a poor chart type), and data-access or privacy issues.

#### Ans

1. **Wrong numbers:** A wrong join can count the same sale more than once, so the revenue looks too high. Wrong filters or different time periods also give wrong results. The Director may then make a bad decision.
2. **Misleading chart:** If the bar axis does not start at zero, a small difference looks very large. A poor chart type, such as a pie or 3D chart, makes comparison difficult.
3. **Data-access or privacy issues:** The agent may show data that the Director is not allowed to see, such as customer personal details or salaries. It could also change the data if it has write access.

#### Explanation / exam prep

- **Wrong join example:** one customer has 2 addresses. Joining sales with addresses counts each sale **twice**.
- **Truncated axis example:** with an axis from 95 to 100, the values 96 and 98 look very different. From 0 to 100, they look almost the same.
- For each risk, write **what can go wrong + the effect**.

---

### c) Propose guardrails for each risk, such as SQL validation, reconciling totals, chart rules enforced by a skill, showing the query for provenance, and human review.

#### Ans

| Risk | Guardrails |
|---|---|
| **Wrong numbers** | **SQL validation:** check tables, joins and filters before running. **Reconcile totals:** the total of all regions must match the official company revenue. Use the official definition of revenue. |
| **Misleading chart** | **Chart rules in a skill:** bars start at zero, no 3D, a suitable chart type. A **validation script** checks the chart before delivery. |
| **Data access and privacy** | **Read-only access**, the user's own permissions, masked personal data and a log of all queries. |
| **All risks** | **Show the query, data source and date (provenance)**, so that others can check the result. **Human review** for important reports. |

#### Explanation / exam prep

- **Guardrail** = a safety rule that prevents mistakes, like the rail on a bridge.
- **Provenance** = where the number came from.
- **Reconcile** = check that two totals match.
- This part has **3 marks**. The question gives five examples, so include all five: SQL validation, totals, chart rules, query, human review.

---

## Q17. [Design] [7 Marks: 3 + 2 + 2]

> **Draw in the exam?** **Nice if you have time** for (a): the dashboard layout.

**Question:** Design a skill called 'Executive Dashboard Builder' for an AI agent.

### a) Outline its instruction file: when the skill should be used, chart-selection rules, color and highlighting rules, title and annotation rules, layout grid and accessibility rules.

#### Ans

**Skill name:** Executive Dashboard Builder

**1. When to use:** When a user asks for an executive dashboard, KPI summary or Board report. Do not use it for one quick chart or for data exploration.

**2. Chart-selection rules:**

| Data | Chart |
|---|---|
| One key number | KPI tile (big number) |
| Trend over time | Line chart |
| Comparing categories | Sorted horizontal bar chart |
| Change between two points | Slopegraph |
| Location data | Map |

Never use 3D charts or dual axes. Bar charts must start at zero.

**3. Colour and highlighting rules:** Use grey for normal data and one brand colour for the key point. Use the same colour for the same meaning everywhere. Use at most two highlight colours in a chart.

**4. Title and annotation rules:** Every chart must have an action title, such as "North revenue is 12% behind target". Use direct labels, and short notes for important events. Show the unit and data source.

**5. Layout grid:** Use a 12-column grid with the most important information at the top-left.
- Row 1: headline and KPI tiles
- Row 2: main charts
- Row 3: supporting details

**6. Accessibility rules:** Use colourblind-safe colours, clear contrast, readable font sizes and alt text. Do not use colour as the only signal.

#### Explanation / exam prep

**Layout, if you have time:**

```
┌──────────────────────────────────────────┐
│ Headline: the main message               │
├─────────┬─────────┬─────────┬────────────┤
│  KPI 1  │  KPI 2  │  KPI 3  │   KPI 4    │
├─────────┴─────────┴──┬──────┴────────────┤
│  Main chart 1        │  Main chart 2     │
├──────────────────────┴───────────────────┤
│  Supporting details        Source, date  │
└──────────────────────────────────────────┘
```

![Executive dashboard layout grid](../images/s7_q17_dashboard_layout.svg)

- The question lists **six headings**. Use them as your headings so the examiner can find each one.
- **Why top-left?** People normally start reading there.
- **KPI** = Key Performance Indicator, an important number for the business.

---

### b) Write a self-check checklist that the agent must run before delivering a dashboard.

#### Ans

**Before delivery, the agent checks:**

- [ ] Is the main message clear at the top?
- [ ] Do all numbers match the query results and official totals?
- [ ] Are the compared time periods the same?
- [ ] Do bar charts start at zero?
- [ ] Is each chart type suitable for its data?
- [ ] Does every chart have an action title that matches the data?
- [ ] Are borders, heavy gridlines and unnecessary legends removed?
- [ ] Are only one or two highlight colours used?
- [ ] Are the colours safe for colourblind users and the text readable?
- [ ] Are the data source and update time shown?
- [ ] Is private data hidden?

If any check fails, the agent must fix the problem and check again.

#### Explanation / exam prep

- **Memory groups:** Message → Numbers → Charts → Design → Access → Privacy.
- For 2 marks, **7 or 8 good points** are enough. Write them as yes/no questions.

---

### c) Explain how you would evaluate the quality of dashboards generated with this skill (test prompts, rubric, human review).

#### Ans

1. **Test prompts:** Prepare many realistic requests with known correct answers, such as "Create a monthly sales dashboard for the CEO". Include difficult cases, such as incomplete data. Compare the results **with and without the skill**.
2. **Rubric:** Give each dashboard a score from 1 to 5 for:
   - accuracy of numbers
   - correct chart choice
   - clear message
   - clean design and layout
   - accessibility
   - privacy

   Accuracy and privacy must always pass.
3. **Human review:** Experts score the dashboards. Executives also do a **5-second test**: they look at the dashboard for five seconds and say its main message. If they answer correctly, the dashboard is clear.

The results are used to improve the skill, and the tests are then run again.

#### Explanation / exam prep

- **Rubric** = a marking scheme, like the one a teacher uses.
- **Three checks to remember:** give it tasks (prompts), give it marks (rubric), ask people (review).
- **Tricky prompt example:** "Make a pie chart of 12 regions". A good skill should suggest a bar chart instead.
