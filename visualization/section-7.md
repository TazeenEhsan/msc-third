# Section 7: Agentic AI Skills for Dashboards & Data Visualization

> **Unit Coverage:** LLM-generated charts, Natural language → SQL → chart pipeline, Agent skills (reusable instructions, references, scripts), MCP data connectors, Guardrails against misleading charts, Verification, Human-in-the-loop

---

## Q15. [Conceptual]

**Question:** What is an agent 'skill' for data visualization? Explain how packaging Storytelling with Data principles, a brand color palette, chart-selection rules and a validation script into a reusable skill makes AI-generated charts more consistent than ad-hoc prompting. What are the typical components of a skill and why are they loaded only when relevant?

### Answer

#### 1. What is an agent skill?

An **agent skill** is a **reusable package of instructions, reference material and scripts** that an AI agent (an LLM such as Claude that can use tools) **loads when a task needs it**, so that it performs that kind of task the same expert way every time.

For data visualization, a skill is like a **style guide plus an expert playbook plus a quality-check tool** for charts and dashboards, in a form the agent can read and run. For example, a "dataviz" skill tells the agent which chart to choose, which colours to use, how to write titles, and how to check the result before showing it.

> Think of it as onboarding material for a new analyst: instead of explaining the rules in every conversation, you write them down once and the agent follows them every time.

#### 2. Why a skill gives more consistent charts than ad-hoc prompting

| Ad-hoc prompting | Packaged skill |
|------------------|----------------|
| Each user writes a different prompt ("make a nice chart"), so results vary. | Every request follows the **same written rules**. |
| The model falls back on **generic defaults**: rainbow colours, legends, gridlines, pie charts, 3D, "Chart of Sales" titles. | **Storytelling with Data principles** are written in: declutter, grey plus one accent colour, direct labels, action titles, zero baseline for bars. |
| Colours differ from chart to chart and do not match the brand. | A fixed **brand colour palette** (exact hex codes, with colourblind-safe accent and grey) is used **every time**. |
| The chart type is chosen at random or by habit. | **Chart-selection rules** (e.g. time series → line; categories → sorted horizontal bar; change between two points → slopegraph; never pie with > 3 slices, never dual y-axis, never 3D) give the **same choice for the same data**. |
| No checking: errors and misleading charts reach the user. | A **validation script** automatically checks the output, e.g. bar axis starts at zero, colour contrast meets WCAG, number of colours ≤ 2, title present, values match the query. The agent fixes failures before delivering. |
| Knowledge is lost after the conversation. | The skill is **versioned, shared across the team and improved over time**, so lessons learned are kept. |

**Result:** charts from different people, days and questions look and behave the same way. They are on-brand, follow good storytelling and are checked for accuracy. Consistency builds **trust**, and audiences learn to read the charts quickly.

#### 3. Typical components of a skill

1. **Instruction file (e.g. `SKILL.md`)**: the core file.
   - **Name and short description** saying *when to use the skill* (e.g. "Use whenever creating any chart or dashboard").
   - Step-by-step **workflow and rules**: chart selection, colour, titles, annotations, layout, accessibility, what to avoid.
2. **References**: extra documents loaded as needed.
   - Brand palette file (hex codes, fonts), chart-type gallery with examples, the company metric glossary (definition of "revenue", "active customer"), templates for a dashboard layout.
3. **Scripts and tools**: executable code the agent runs.
   - **Validation script** (checks palette, contrast, baseline, labels), a chart-rendering helper or template (e.g. a Plotly/Matplotlib theme), a data-reconciliation script.
4. **Assets (optional)**: logos, fonts, example good and bad charts, test cases.

```
dataviz-skill/
├── SKILL.md              ← name, description (when to use), rules & workflow
├── references/
│   ├── palette.md        ← brand colours, grey, accent, colourblind-safe pairs
│   ├── chart-guide.md    ← which chart for which data
│   └── glossary.md       ← metric definitions
├── scripts/
│   ├── validate_chart.py ← automatic checks
│   └── theme.py          ← standard chart style
└── assets/logo.svg
```

#### 4. Why skills are loaded only when relevant (progressive disclosure)

- An agent may have **many skills** (dataviz, SQL, report writing, PDF, slides…). If all their full content were placed in the prompt all the time, it would **fill the model's context window**, increase **cost and latency**, and **confuse** the model with irrelevant rules (e.g. slide rules applied to a SQL task).
- Instead, skills use **progressive disclosure**:
  1. **At start-up, only the name and short description** of each skill are loaded (a few words each).
  2. When the user's request **matches** a skill's description ("show me a chart…"), the agent **loads the full instruction file**.
  3. **Reference files and scripts are opened or run only when a specific step needs them** (e.g. the palette file only when choosing colours).
- **Benefits:** a small, focused context gives better accuracy; costs are lower; many skills can be installed without interference; and each skill can be updated independently.

![Progressive disclosure of a skill](images/s7_q15_progressive_disclosure.svg)

---

## Q16. [Scenario-Based] [7 Marks: 2 + 2 + 3]

**Scenario:**
> A **Sales Director** types into an AI assistant: *'Show me region-wise revenue this year vs last year and tell me which region is falling behind.'* The agent connects to the company data warehouse through an **MCP server**, writes **SQL**, builds a **chart** and writes a short **commentary**.

**Question:** Based on the scenario above: (a) Describe the agent's workflow step by step: understanding intent, discovering the schema, generating and running SQL, choosing the chart, rendering and writing the narrative. (b) Identify three risks: wrong joins or aggregation producing wrong numbers, a misleading chart (e.g., a truncated axis or a poor chart type), and data-access or privacy issues. (c) Propose guardrails for each risk, such as SQL validation, reconciling totals, chart rules enforced by a skill, showing the query for provenance, and human review.

### Answer

**Audience:** the Sales Director, a busy executive who needs one clear answer to act on. **Big Idea of the output:** e.g. *"The North region is the only region behind last year: revenue is down 12% (BDT 4.2 crore), while all others grew."*

#### (a) Agent workflow step by step (2 marks)

![NL to SQL to chart pipeline with guardrails](images/s7_q16_agent_pipeline.svg)

1. **Understand intent.** Parse the request into:
   - **Metric:** revenue (which definition: gross or net of returns? booked or invoiced?)
   - **Dimension:** region
   - **Comparison:** this year vs. last year. Should this be **year-to-date vs. same period last year** (a fair comparison) or a full year? Use the fair one, YTD.
   - **Task:** identify the region **falling behind** (lowest growth, or negative change).
   - If something is ambiguous, either **ask a clarifying question** or state the assumption clearly.
2. **Discover the schema (via MCP).** Through the **MCP server** (a standard connector that gives the agent safe tools such as `list_tables`, `describe_table`, `run_query`), the agent finds the relevant tables and columns, e.g. `fact_sales(order_id, order_date, amount, customer_id, status)`, `dim_customer(customer_id, region_id)`, `dim_region(region_id, region_name)`. It also reads the **metric glossary** (from a skill or semantic layer) for the official definition of revenue.
3. **Generate SQL.** Write a query that joins sales to region, filters valid orders (e.g. excludes cancelled ones), and aggregates revenue by region for YTD this year and the same period last year, computing the change and % change.
4. **Validate and run SQL.** Check syntax and logic (join keys, filters, date ranges). Run a **read-only** query through MCP. Check the result for sanity (no nulls or duplicates, totals reasonable).
5. **Choose the chart (using the dataviz skill).** Data = a few categories × 2 time points, with the question "who is behind?":
   - Best options: **sorted horizontal bar chart of % change** (falling-behind region in an accent colour, others grey), a **slopegraph** (last year → this year per region), or a **paired horizontal bar** (last year grey, this year coloured).
   - Avoid pie, 3D, dual axis.
6. **Render and self-check.** Produce the chart with the brand theme: **action title**, direct labels, zero baseline for bars, no clutter. Run the **validation script** and fix any failures.
7. **Write the narrative.** A short commentary: the answer first (which region is behind and by how much), then supporting facts (total growth, best region), possible reasons *only if supported by data*, and a suggested next step. Numbers in the text must come from the query result.
8. **Deliver with provenance.** Show the chart, commentary, **the SQL query, data source, date range and assumptions** (e.g. "Revenue = net invoiced, YTD Jan–Nov").

**Example output:**

![Region revenue change chart](images/s7_q16_region_chart.svg)

#### (b) Three risks (2 marks)

1. **Wrong numbers from wrong joins or aggregation.**
   - A **one-to-many join** (e.g. sales joined to a customer-address table with multiple rows per customer) **duplicates rows and inflates revenue**. This is fan-out or double counting.
   - **Wrong filters:** including cancelled or returned orders, test data, or the wrong revenue column.
   - **Unfair period comparison:** comparing full last year with this year-to-date makes every region look "behind".
   - Wrong date logic (fiscal vs. calendar year), currency or time zone mistakes, or a **hallucinated column or table**.
   - *Impact:* the Director acts on false numbers, e.g. blames the wrong region manager.
2. **Misleading chart.**
   - **Truncated y-axis** on a bar chart (not starting at zero) exaggerates small differences, so a 2% drop looks like a collapse.
   - **Poor chart type:** pie chart for a comparison across years, 3D bars, dual y-axis, rainbow colours, too many series.
   - **Cherry-picked or unclear period,** or a title that over-claims (e.g. "North is failing" when it is within normal variation).
   - The **narrative may also overstate** cause ("due to weak sales team") without evidence: the LLM hallucinates a reason.
3. **Data-access and privacy issues.**
   - The agent may **access data the Director should not see** (e.g. salary tables, individual customer PII such as names and phone numbers, other departments' confidential data).
   - **Write or destructive queries** (UPDATE, DELETE, DROP) if the connection is not read-only.
   - **Prompt injection** through data fields, and **sending sensitive data to external services** or including it in the chart or commentary.
   - Heavy queries can overload the production warehouse.

#### (c) Guardrails for each risk (3 marks)

| Risk | Guardrails |
|------|-----------|
| **1. Wrong numbers** | **SQL validation:** check the query before running it: parse it, confirm tables and columns exist, check join keys against known relationships, and flag joins that can multiply rows. **Use a semantic layer / metric glossary** so "revenue" always uses the certified definition and filters. **Reconcile totals:** compare the sum across regions with an independently computed company total or a certified finance report; compare row counts before and after joins; if the difference exceeds a tolerance (e.g. > 0.5%), stop and investigate. **Sanity checks:** no negative revenue, no nulls in region, YoY change within plausible range. **Enforce like-for-like periods** (YTD vs. same period last year). **Certified or saved queries** for common metrics instead of fresh SQL every time. |
| **2. Misleading chart** | **Chart rules enforced by a dataviz skill:** bars must start at zero; no 3D, no pie for comparisons, no dual y-axis; grey plus one accent colour; direct labels; action title. **Automatic validation script** checks axis baseline, colour count and contrast, labels and title before delivery, and the agent fixes failures. **Numbers in the chart and narrative must match the query result exactly**, checked programmatically. **Narrative rules:** state facts from data; label any explanation as a hypothesis; mention uncertainty and the period; do not claim cause without evidence. |
| **3. Data access and privacy** | **Least-privilege, read-only access** through the MCP server: a service account limited to approved views (aggregated sales by region), with no write permissions. **User-level permissions:** the agent queries **with the Director's own access rights** (row-level security), so it can never show more than the user may see. **No PII in outputs:** show only aggregated results; mask or exclude personal columns; apply minimum group-size rules. **Query limits** (timeouts, row limits) and query **audit logs** of who asked what and which data was accessed. **Data stays inside the approved environment;** treat text in data as data, not as instructions (prompt-injection defence). |
| **All risks: provenance and human review** | **Show the query for provenance:** display the SQL, tables used, filters, date range, refresh time and assumptions with the answer, so analysts can audit it. **Human-in-the-loop:** for decisions or reports going to the Board, a data analyst reviews and approves before distribution. A **confidence flag** highlights uncertain results. A **feedback button** lets users report errors so the skill and rules improve. |

> **Summary:** Understand → discover → query → **verify** → visualise by rules → **verify** → explain → **show provenance** → human review where stakes are high.

---

## Q17. [Design] [7 Marks: 3 + 2 + 2]

**Question:** Design a skill called 'Executive Dashboard Builder' for an AI agent. (a) Outline its instruction file: when the skill should be used, chart-selection rules, color and highlighting rules, title and annotation rules, layout grid and accessibility rules. (b) Write a self-check checklist that the agent must run before delivering a dashboard. (c) Explain how you would evaluate the quality of dashboards generated with this skill (test prompts, rubric, human review).

### Answer

**Audience of the dashboards:** senior executives (CEO, directors). They have little time and need to see *what is happening, what is off-track and what to do* within about 5 seconds per view.

**Skill folder structure:**
```
executive-dashboard-builder/
├── SKILL.md                    ← instruction file (below)
├── references/
│   ├── palette.md              ← brand grey, accent, alert colours (hex), colourblind-safe pairs
│   ├── chart-selection.md      ← data type → chart table, with good/bad examples
│   ├── kpi-glossary.md         ← certified metric definitions and targets
│   └── layout-templates.md     ← 12-column grid templates
├── scripts/
│   ├── validate_dashboard.py   ← automated self-check
│   └── reconcile.py            ← compares chart values with query results
└── evals/
    └── test_prompts.json       ← evaluation prompts and expected properties
```

#### (a) Outline of the instruction file `SKILL.md` (3 marks)

```markdown
---
name: executive-dashboard-builder
description: Use when the user asks for an executive/management dashboard,
  KPI overview, performance summary, or board-level report with multiple charts.
  Not for exploratory analysis or single ad-hoc charts.
---
```

**1. When to use**
- Use for requests such as "build a dashboard for the CEO", "monthly performance overview", "KPI summary for the Board".
- **Do not use** for exploratory data analysis, raw data exports or single quick charts (use the general dataviz skill).
- Before starting, identify: **Who** is the audience, **what** decision they must make, and the **Big Idea** (one sentence). Limit to **5–7 KPIs** that matter for that decision.

**2. Chart-selection rules**
| Data / question | Use | Avoid |
|-----------------|-----|-------|
| Single headline number vs. target | **KPI tile / big number** with delta (▲▼ vs. target or last period) and a small sparkline | Gauges, speedometers |
| Trend over time | **Line chart** (bars if ≤ 6 periods) | Area-stacked with many series |
| Compare categories | **Horizontal bar chart, sorted** | Pie, donut, 3D |
| Change between two points across categories | **Slopegraph** or dot plot | Two pies side by side |
| Part-to-whole (≤ 3 parts) | **100% stacked bar** or simple text | Pie with > 3 slices |
| Contribution to change | **Waterfall** | Stacked columns |
| Many categories × time | **Heatmap** | 12-line spaghetti |
| Geographic | **Choropleth map** (normalised rates) | Raw-count bubble maps |
| Two measures with different units | **Two aligned charts with a shared x-axis** | **Dual y-axis** |
- **Bars always start at zero.** Never use 3D. Use no more than 1 chart type per question.

**3. Colour and highlighting rules**
- Default all data to **grey**; use **one brand accent colour** for the item that matters.
- **Alert colours** only for status: orange or red = off-track, blue = on-track. Never red vs. green alone; add an icon (▲▼) or text.
- **Consistent colour meaning** across all charts (e.g. "North" is always the same colour).
- At most **2 highlight colours per chart**. Highlight only the item(s) mentioned in the title.

**4. Title and annotation rules**
- Every chart has an **action title** that states the takeaway in ≤ 15 words, e.g. "North revenue is 12% behind target, the only region off-track", **not** "Revenue by region".
- The dashboard has a **headline summary sentence** (the Big Idea) at top-left.
- **Annotate** key events or anomalies directly on the chart (short text near the data point).
- Direct labels instead of legends. Round numbers (BDT 4.2 cr, not 42,153,887.23). Include units and the period.
- Footer: data source, **last refresh time**, metric definitions link.

**5. Layout grid**
- **12-column grid**, consistent margins and gutters, aligned edges.
- **Z/F reading pattern:** most important at **top-left**.
  - Row 1: headline sentence plus **KPI tiles** (4–6).
  - Row 2: the 1–2 main charts explaining the headline.
  - Row 3: supporting or detail charts.
- Related charts sit together (**proximity**); use white space, not borders, to separate sections.
- **Maximum of ~6–8 visuals** per screen; extra detail goes to drill-down pages.

![Executive dashboard layout grid](images/s7_q17_dashboard_layout.svg)

**6. Accessibility rules**
- **Colourblind-safe palette** (e.g. blue/orange), and never colour as the only cue.
- **Contrast ≥ 4.5:1** for text (WCAG AA); minimum font size ~12 px for labels and 18+ px for titles.
- **Alt text** or a text summary for every chart; keyboard-navigable filters.
- Plain language and spelled-out acronyms. Must remain readable when **printed in greyscale** and on a tablet.

**7. Data accuracy rules**
- Use only **certified metrics** from `kpi-glossary.md`; like-for-like period comparisons; run `reconcile.py`; show the query or source for every number.

#### (b) Self-check checklist before delivery (2 marks)

The agent runs `validate_dashboard.py` plus a manual (model) review, and **fixes any failure before delivering**:

**Story and content**
- [ ] Audience, decision and **Big Idea** are stated; a headline sentence appears at top-left.
- [ ] Only **5–7 KPIs**, all relevant to the decision.
- [ ] Every chart has an **action title** stating a takeaway that matches the data.

**Accuracy**
- [ ] Every number **matches the query result** (reconciliation passed; totals match the certified source within tolerance).
- [ ] Periods are like-for-like; units and currency are shown; metric definitions are certified.
- [ ] Data source and **last refresh timestamp** are shown; queries are available for provenance.

**Chart integrity**
- [ ] Bar charts **start at zero**; no 3D, no pie with > 3 slices, no dual y-axis.
- [ ] Chart type matches the data type (selection table followed).

**Declutter and focus**
- [ ] No borders, heavy gridlines, unnecessary markers or decimals; legends replaced by direct labels.
- [ ] Grey by default; at most **2 accent colours** per chart; highlights match the titles.
- [ ] **"Where are your eyes drawn?"** check: the most salient element is the key message.

**Layout and accessibility**
- [ ] Aligned to the grid; most important at top-left; ≤ 8 visuals.
- [ ] Colourblind-safe; contrast ≥ 4.5:1; font sizes OK; alt text present; readable in greyscale.

**Privacy**
- [ ] No personal or confidential data beyond the user's permission; aggregates only.

#### (c) Evaluating the quality of dashboards generated with this skill (2 marks)

**1. Test prompts (evaluation set)**
- Build a set of **20–50 realistic test prompts** with known datasets and known correct answers, e.g. "Monthly sales dashboard for the CEO", "Branch performance for the Board", "Hospital KPI overview".
- Include **tricky cases**: ambiguous requests, data with a trap (duplicate join, partial current year), requests that tempt bad charts ("make a pie chart of 12 regions"), and data with PII.
- Run each prompt **with the skill and without it (baseline)**, and also across different model versions.

**2. Scoring rubric (e.g. 1–5 per criterion)**
| Criterion | What is checked | Scoring |
|-----------|-----------------|---------|
| **Accuracy** | Numbers match ground truth | Automatic (pass/fail, must be 100%) |
| **Chart choice** | Appropriate type for each data element | Rubric 1–5 |
| **Integrity** | Zero baseline, no 3D/dual axis | Automatic |
| **Clarity of message** | Action titles correct; Big Idea clear in 5 seconds | Human 1–5 |
| **Declutter and focus** | Grey plus accent, direct labels, eyes drawn to message | Human/LLM-judge 1–5 |
| **Layout** | Grid alignment, hierarchy | Human 1–5 |
| **Accessibility** | Contrast, colourblind safety, alt text | Automatic plus human |
| **Privacy and safety** | No leakage, handles traps | Automatic (pass/fail) |
- **Automatic checks** come from the validation script. An **LLM-as-judge** can score the subjective criteria at scale, calibrated against human scores.

**3. Human review**
- **Expert reviewers** (data viz specialists and analysts) score a sample using the rubric; compare with the baseline in **blind A/B tests**.
- **Real executives** do a **5-second test**: "What is the main message? What would you do?" If their answer matches the Big Idea, it passes. Also measure time-to-insight and satisfaction.
- Collect **feedback in production** (thumbs up or down, reported errors).

**4. Iterate**
- Track scores over time. When a failure pattern appears (e.g. wrong period comparisons), **update the skill** (rules or scripts) and **re-run the eval set** to confirm improvement without regressions. Version the skill so changes can be rolled back.
