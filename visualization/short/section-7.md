# Section 7: Agentic AI Skills for Dashboards & Data Visualization (Short)

## Q15. [Conceptual]

**Question:** What is an agent 'skill' for data visualization? Explain how packaging Storytelling with Data principles, a brand color palette, chart-selection rules and a validation script into a reusable skill makes AI-generated charts more consistent than ad-hoc prompting. What are the typical components of a skill and why are they loaded only when relevant?

### Answer

**Skill:** a **reusable package of instructions, references and scripts** that an AI agent loads when a task needs it, so it does that task the same expert way every time.

**Why more consistent than ad-hoc prompting**
- Ad-hoc prompts vary between users, and the model falls back on defaults (rainbow colours, legends, pie charts).
- A skill fixes:
  - **SWD principles:** declutter, grey plus accent, action titles, zero baseline.
  - **Brand palette:** the same colours every time.
  - **Chart-selection rules:** same data gives the same chart.
  - **Validation script:** checks the output before delivery.
- It is versioned and shared, so the same rules apply to every user.

**Components:** `SKILL.md` (name, description of when to use, rules and workflow) + **references** (palette, chart guide, glossary) + **scripts** (validation, theme) + assets.

**Loaded only when relevant (progressive disclosure):** only the name and description are always loaded. The full instructions load when a request matches, and references or scripts only when a step needs them. This keeps the context small, makes results more accurate, lowers cost, and lets many skills coexist without interfering.

![Progressive disclosure](../images/s7_q15_progressive_disclosure.svg)

---

## Q16. [Scenario-Based] [7 Marks: 2 + 2 + 3]

**Scenario:**
> A **Sales Director** types into an AI assistant: *'Show me region-wise revenue this year vs last year and tell me which region is falling behind.'* The agent connects to the company data warehouse through an **MCP server**, writes **SQL**, builds a **chart** and writes a short **commentary**.

**Question:** (a) Describe the agent's workflow step by step: understanding intent, discovering the schema, generating and running SQL, choosing the chart, rendering and writing the narrative. (b) Identify three risks: wrong joins or aggregation producing wrong numbers, a misleading chart (e.g., a truncated axis or a poor chart type), and data-access or privacy issues. (c) Propose guardrails for each risk, such as SQL validation, reconciling totals, chart rules enforced by a skill, showing the query for provenance, and human review.

### Answer

**Audience:** the Sales Director. **Big Idea:** e.g. "North is the only region behind, down 12% YTD."

**(a) Workflow**
1. **Intent:** metric = revenue, by region, YTD vs. the same period last year, find the laggard.
2. **Schema:** discover tables and columns via MCP; use the metric glossary.
3. **SQL:** join sales → region, filter valid orders, aggregate both periods.
4. **Validate and run:** read-only query; sanity checks.
5. **Chart:** sorted horizontal bar of % change (laggard in orange) or a slopegraph.
6. **Render and self-check:** brand theme, action title, validation script.
7. **Narrative:** answer first, supported only by data.
8. **Deliver** with the SQL, sources and assumptions.

![Pipeline](../images/s7_q16_agent_pipeline.svg)

**(b) Risks**
1. **Wrong numbers:** fan-out joins double count; wrong filters; unfair periods (full year vs. YTD); hallucinated columns.
2. **Misleading chart:** truncated bar axis, pie or 3D, dual axis; a narrative that claims causes without evidence.
3. **Access and privacy:** seeing restricted data or PII, write queries, prompt injection, data leaving the system.

**(c) Guardrails**

| Risk | Guardrails |
|------|-----------|
| Wrong numbers | SQL validation (join keys, row counts), certified metric definitions, **reconcile totals** with a finance report, like-for-like periods |
| Misleading chart | **Chart rules enforced by the skill** (zero baseline, no 3D or dual axis, grey plus accent), validation script, chart and text numbers checked against the query |
| Access and privacy | **Read-only, least-privilege** MCP access, the user's own row-level permissions, no PII (aggregates only), audit logs |
| All | **Show the query for provenance**, **human review** for high-stakes outputs, feedback loop |

![Region chart](../images/s7_q16_region_chart.svg)

---

## Q17. [Design] [7 Marks: 3 + 2 + 2]

**Question:** Design a skill called 'Executive Dashboard Builder' for an AI agent. (a) Outline its instruction file: when the skill should be used, chart-selection rules, color and highlighting rules, title and annotation rules, layout grid and accessibility rules. (b) Write a self-check checklist that the agent must run before delivering a dashboard. (c) Explain how you would evaluate the quality of dashboards generated with this skill (test prompts, rubric, human review).

### Answer

**(a) `SKILL.md` outline**
- **When to use:** executive or Board dashboards and KPI overviews (not exploration or single charts). First define the audience, the decision, the Big Idea and 5–7 KPIs.
- **Chart selection:** KPI → big-number tile; trend → line; categories → sorted horizontal bar; two points → slopegraph; contribution → waterfall; geography → choropleth of rates. **Never** pie (> 3 slices), 3D or dual axis. Bars start at zero.
- **Colour:** grey by default, one accent colour; alert colour only for off-track items; consistent meaning; at most 2 highlights.
- **Titles and annotations:** an action title (takeaway) on every chart, a headline sentence at top, annotations for anomalies, direct labels, rounded numbers, source and refresh time.
- **Layout:** 12-column grid, Z-pattern: headline → KPI tiles → main chart(s) → supporting; at most 6–8 visuals; white space instead of borders.
- **Accessibility:** colourblind-safe, contrast ≥ 4.5:1, readable font sizes, alt text, works in greyscale.

![Layout](../images/s7_q17_dashboard_layout.svg)

**(b) Self-check checklist**
- [ ] Big Idea headline present; 5–7 relevant KPIs
- [ ] Every chart has an action title that matches the data
- [ ] Numbers reconciled with query and certified source; periods like-for-like
- [ ] Bars start at zero; no 3D, pie or dual axis
- [ ] Clutter removed; grey plus at most 2 accents; direct labels
- [ ] "Where are your eyes drawn?" lands on the key message
- [ ] Grid aligned; colourblind-safe; contrast OK; alt text
- [ ] Source and refresh time shown; no restricted or personal data

**(c) Evaluation**
- **Test prompts:** 20–50 realistic and tricky cases (traps, bad-chart requests, PII), run with and without the skill.
- **Rubric (1–5):** accuracy (automatic, must pass), chart choice, integrity, clarity of message, declutter and focus, layout, accessibility, privacy.
- **Human review:** expert blind A/B scoring plus an executive **5-second test** ("what is the message?"); production feedback.
- **Iterate:** fix the skill and re-run the evaluation set to check for regressions.
