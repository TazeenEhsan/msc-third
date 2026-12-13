# Section 8: Synthesis — Comprehensive Design Question (Short)

## Q18. [Design] [7 Marks]

**Scenario:**
> A city corporation in Dhaka wants **(1) a public dengue dashboard for citizens** and **(2) a weekly briefing for the Mayor**. Data available: **daily cases by ward, hospital bed occupancy, larva survey results by ward, rainfall, and a network of linked case clusters** (patients connected by shared locations). The city also wants an **AI agent that refreshes the dashboard daily and drafts the weekly briefing**.

**Question:** Propose a complete solution covering: (a) audience analysis and a Big Idea for each audience (public vs. Mayor); (b) chart choices for each data type, including a map and a graph visualization of case clusters; (c) decluttering and focus strategy for the dashboard; (d) the agentic pipeline and the skills it should use; (e) guardrails for accuracy, misleading visuals and patient privacy; (f) the narrative structure and slide titles of the weekly briefing.

### Answer

**(a) Audiences and Big Ideas**

| | Public | Mayor |
|--|--------|-------|
| Who | Citizens on mobile, non-experts, Bangla/English | Busy decision-maker, weekly 10 minutes |
| Need | Is my ward at risk? What should I do? | Where is it worse, why, and where to send resources? |
| **Big Idea** | "Cases are rising in your area after heavy rain. Empty standing water today and seek care early for fever." | "Cases rose 35%, concentrated in 4 high-larva wards with 2 growing clusters. Redirect field teams and add beds now." |

**(b) Chart choices**
- **Cases over time:** 7-day-average line chart.
- **Cases by ward:** **choropleth map of cases per 100k** (rates, sequential orange scale) plus a sorted bar of the top wards.
- **Beds:** horizontal bars with a 90% reference line (public view: a "beds available" list).
- **Larva:** a map layer, plus a scatter of larva vs. cases (Mayor).
- **Rainfall:** columns **aligned above or below** the case line on a shared x-axis (no dual axis).
- **Clusters:** **force-directed node-link graph** (locations plus anonymised cases); growing clusters in orange, the rest grey (internal only; the public sees hotspot names).
- **KPIs:** big-number tiles.

![Case clusters](../images/s8_q18_case_clusters.svg)

**(c) Declutter and focus**
- Remove borders, gridlines, markers and decimals; use direct labels; at most 6 visuals; white space and grid alignment.
- **Grey plus orange** for risky wards and hospitals; action titles; reference lines; annotations ("heavy rain").
- Z-layout: headline → KPIs → map → trend → hospitals and "What you should do" panel. Run the "Where are your eyes drawn?" check.

![Public dashboard](../images/s8_q18_public_dashboard.svg)

**(d) Agentic pipeline and skills**
Ingest (MCP connectors, read-only) → validate and clean → analyse (rates, trends, clusters) → visualise → verify → **daily auto-publish** (only if checks pass) / **weekly briefing draft → human review** → Mayor.
**Skills:** data-quality/epi-metrics, dataviz/dashboard, geo-map, graph-viz, storytelling/briefing, privacy.

![Pipeline](../images/s8_q18_agent_pipeline.svg)

**(e) Guardrails**
- **Accuracy:** certified definitions; reconcile with official totals; freshness checks; mark the last days as provisional; hold anomalies for a human; show provenance.
- **Misleading visuals:** rates not counts on maps; fixed colour scales across weeks; zero baselines; no dual axis or 3D; calm, non-alarming public design; causes stated only as associations.
- **Privacy:** no personal data in public views; ward-level aggregates; **suppress small numbers (< 5)**; anonymised clusters with role-based access; de-identify data before the agent sees it.

**(f) Weekly briefing**
**Structure:** setup (situation) → conflict (rising, concentrated, hospitals under pressure) → why (rain, larva, clusters) → resolution plus **call to action**; Bing–Bang–Bongo.

**Slide titles (horizontal logic)**
1. Cases rose 35% this week; acting now in 4 wards can stop the surge
2. Cases have risen for 3 straight weeks, following heavy rain
3. Four wards account for 40% of new cases
4. These same wards have the highest larva density
5. Two linked clusters around a market and a school are still growing
6. Two hospitals are above 90% capacity
7. Decisions today: redirect field teams, add 80 beds, launch ward alerts

![Storyboard](../images/s8_q18_briefing_storyboard.svg)
