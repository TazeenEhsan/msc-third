# Section 8: Synthesis — Comprehensive Design Question

> **Unit Coverage:** All units: context, chart choice, decluttering, focus, storytelling, graph visualization, agentic AI for dashboards
>
> **Note:** This is a high-mark integrative question. Practise sketching the dashboard layout and the briefing storyboard.

---

## Q18. [Design] [7 Marks]

**Scenario:**
> A city corporation in Dhaka wants **(1) a public dengue dashboard for citizens** and **(2) a weekly briefing for the Mayor**. Data available: **daily cases by ward, hospital bed occupancy, larva survey results by ward, rainfall, and a network of linked case clusters** (patients connected by shared locations). The city also wants an **AI agent that refreshes the dashboard daily and drafts the weekly briefing**.

**Question:** Propose a complete solution covering: (a) audience analysis and a Big Idea for each audience (public vs. Mayor); (b) chart choices for each data type, including a map and a graph visualization of case clusters; (c) decluttering and focus strategy for the dashboard; (d) the agentic pipeline and the skills it should use; (e) guardrails for accuracy, misleading visuals and patient privacy; (f) the narrative structure and slide titles of the weekly briefing.

### Answer

*(Numbers below are illustrative assumptions for the example.)*

#### (a) Audience analysis and Big Idea for each audience

| | **Public (citizens)** | **Mayor** |
|--|----------------------|-----------|
| **Who** | Residents of all ages and education levels, mostly on **mobile phones**, many reading Bangla; not data experts. | Senior decision-maker; limited time (~10 min weekly); responsible for resources and public accountability. |
| **What they need to know or do** | *Is my ward at risk right now? What should I do?* (Remove standing water, use nets, seek care early, which hospitals have beds.) | *Where is it getting worse, why, and where should resources go this week?* (Fogging teams, larva-control drives, hospital capacity, public messaging.) |
| **How** | Public web/mobile dashboard, **bilingual (Bangla/English)**, simple visuals, refreshed daily. | Weekly briefing deck (5–6 slides) presented live, plus a printable PDF. |
| **Tone** | Calm, clear, actionable; not alarming. | Direct, decision-focused, with a clear ask. |

**Big Idea (public):** *"Dengue cases are rising in your area after this week's heavy rain. Empty standing water around your home today and seek care early if you have a fever, because early action prevents severe illness."*

**Big Idea (Mayor):** *"Cases rose 35% this week, concentrated in four wards (e.g. 12, 17, 23 and 34) where larva density is highest and two linked clusters are spreading. Redirecting fogging and larva-control teams to these wards now, and adding beds at two hospitals near capacity, can stop the surge before peak monsoon."*

#### (b) Chart choices for each data type

| Data | Chart choice | Justification |
|------|-------------|---------------|
| **Daily cases by ward: trend** | **Line chart of the 7-day rolling average** of city-wide daily cases (raw daily bars in light grey behind). On the public view, the user's selected ward is highlighted against the city in grey. | Line shows trend over time. The rolling average removes daily reporting noise (weekend dips). |
| **Daily cases by ward: geography** | **Choropleth map of wards**, coloured by **cases per 100,000 population (last 7 days)** using a **sequential single-hue scale** (light → dark orange), with 4–5 classes. A "your ward" search on the public dashboard. | Shows *where*. **Rates, not raw counts**, so large-population wards do not look worse just because they are big. A sequential scale is intuitive (darker = worse). |
| **Ward ranking / change** | **Sorted horizontal bar chart** of the top 10 wards by weekly increase; the 4 priority wards in accent colour. | Easy comparison and ranking. Bar labels are readable. |
| **Hospital bed occupancy** | **Horizontal bar chart per hospital** (occupancy %) with a **90% reference line**; hospitals above the line in alert colour. On the public dashboard: a simple **table or list of "beds available"** with status icons. | Bars plus a reference line show capacity risk instantly. Citizens need actionable "where to go" information more than percentages. |
| **Larva survey (Breteau Index) by ward** | **Second choropleth map** (or a toggle on the same map) of larva density; or a **scatter plot of larva index vs. cases per ward** for the Mayor, with the 4 priority wards highlighted. | The map shows breeding hotspots. The scatter shows the **relationship**: high-larva wards also have high cases, which justifies sending larva-control teams there. |
| **Rainfall** | **Column chart of weekly rainfall aligned above the case line chart, sharing the same x-axis** (two vertically stacked panels, *not* a dual y-axis). Optional annotation: "Cases typically rise 2–3 weeks after heavy rain". | Shows the lagged relationship while avoiding the misleading dual-axis. |
| **Linked case clusters (network)** | **Node-link graph, force-directed layout** (Mayor/internal only). **Nodes = anonymised cases** (or better, aggregated **locations**); **edges = shared location** (same building, school, market, hospital) within the transmission window. **Colour = cluster (community)**; growing clusters in accent colour, stable ones grey. **Node size = number of cases** (for location nodes) or degree. Clusters can also be shown as **pins on the map**. | Shows how cases are connected and which clusters are **spreading**, so field teams know which locations to target. Filtering to active clusters (last 14 days) avoids a hairball. For the **public**, show only **aggregated hotspot locations** (e.g. "Market area, Ward 17"), never person-level links. |
| **Headline KPIs** | **Big-number tiles**: new cases this week (▲ +35%), cases per 100k, hospital beds available, wards in "high-risk" status. | Simple text is most effective for one or two key numbers. |

![Case cluster network](images/s8_q18_case_clusters.svg)

**Avoided:** pie charts, 3D maps, rainbow colour scales, dual y-axes, raw-count bubble maps.

#### (c) Decluttering and focus strategy for the dashboard

**Decluttering**
- Remove borders, background shading, heavy gridlines, data markers and unnecessary decimals (show "1,240 cases", not "1,240.00").
- **Direct labels** instead of legends; horizontal axis labels; left-aligned titles.
- **Limit to ~6 visuals per screen**; details (per-hospital table, full ward list) go to drill-down or "more" pages.
- Use **white space and alignment** on a grid, not boxes, to separate sections (proximity).
- On **mobile**, stack the visuals vertically in order of importance.

**Focus (preattentive attributes)**
- **Grey by default; one accent colour (orange)** only for what matters: rising wards, the selected "my ward", hospitals over 90%.
- **Action titles** on every chart, e.g. "Cases have risen for 3 weeks after heavy rain"; "4 wards account for 40% of new cases".
- **Reference lines** (90% bed capacity, alert threshold for cases per 100k) and **annotations** ("Heavy rain 2–5 Aug").
- **Visual hierarchy (Z-pattern):** top-left headline sentence and KPI tiles → map (largest element) → trend → hospitals and actions.
- **Public view:** a clear **"What you should do"** panel with icons (empty water containers, use nets, visit hospital if fever > 2 days, hotline number). The data leads to action.
- Run the **"Where are your eyes drawn?"** test on both the public and the Mayor views.

**Dashboard layout sketch (public):**

![Public dengue dashboard](images/s8_q18_public_dashboard.svg)

#### (d) Agentic pipeline and the skills it uses

![Agentic pipeline](images/s8_q18_agent_pipeline.svg)

**Steps:**
1. **Ingest (daily, scheduled):** pull new data through **MCP data connectors** from the health department case database, the hospital bed system, the larva survey records and the weather service (rainfall). Read-only access.
2. **Validate and clean:** schema checks, duplicate case removal, missing wards, **late-reporting adjustment** (mark the last 2–3 days as provisional), outlier detection.
3. **Analyse:** compute cases per 100k by ward, 7-day averages, week-on-week change, high-risk ward classification, the larva–cases relationship, the rainfall lag; build the **cluster graph** (community detection; flag growing clusters).
4. **Visualise:** refresh the public dashboard; generate the Mayor's briefing charts.
5. **Verify:** run the self-check and reconciliation scripts, and the privacy scan.
6. **Publish or draft:** (a) **daily public dashboard**: auto-publish if every check passes, otherwise hold and alert a human; (b) **weekly briefing**: the agent drafts slides and talking points, which an epidemiologist and the comms officer review before they reach the Mayor (**human-in-the-loop**).

**Skills the agent should use:**
| Skill | Purpose |
|-------|---------|
| **Data-quality / epi-metrics skill** | Certified definitions (case, ward of residence, rate per 100k), rolling averages, late-reporting rules, risk thresholds. |
| **Dataviz / dashboard skill** (like the "Executive Dashboard Builder") | Chart-selection rules, grey plus accent palette, action titles, map rules (rates, sequential scale), no dual axis, accessibility, validation script. |
| **Geo-map skill** | Ward boundary files, choropleth classification, population denominators. |
| **Graph-visualization skill** | Building the cluster network, community detection, hairball reduction, aggregation to locations, privacy-safe encodings. |
| **Briefing / storytelling skill** | Big Idea, narrative arc, action-title slide template, horizontal-logic check, Bangla/English writing style. |
| **Privacy skill** | De-identification rules, k-anonymity / minimum cell size, location coarsening, PII scanner. |

#### (e) Guardrails

**Accuracy**
- **Certified metric definitions** and population denominators; **reconcile** totals with official health department figures (daily total = sum of wards; tolerance check).
- **Data-freshness checks:** if a source has not updated, show "data delayed" rather than a false drop. **Mark the last 2–3 days as provisional** (lighter shade or dashed line) because of reporting delays.
- **Anomaly detection:** a sudden 300% jump or drop is held for human verification before publication.
- **Provenance:** show sources, refresh time and methods; keep queries and logs for audit.
- The narrative states only facts supported by the data. Causal claims (e.g. rain → cases) are phrased as associations, and an epidemiologist must approve them.

**Misleading visuals**
- Dataviz skill rules enforced by the validation script: **bars start at zero**, **rates not raw counts on maps**, **consistent colour scale across weeks** (fixed class breaks, so a map does not look "worse" just because the scale changed), no dual y-axis, no 3D, no rainbow scales.
- Consistent time windows; avoid cherry-picked periods; show uncertainty and provisional data clearly.
- **Public tone check:** avoid alarming red-everywhere designs. Use calm colours with clear actions, so the public is warned without panic.

**Patient privacy**
- **No personal data on any public view**: no names, phone numbers, NID, exact addresses or person-level points.
- **Aggregate to ward level** and apply **small-number suppression** (e.g. show "< 5" when a ward has fewer than 5 cases) to prevent re-identification.
- **Cluster network:** public = aggregated hotspot locations only (e.g. "Market area, Ward 17"). Internal = **anonymised case IDs**, role-based access for health officers only, with an audit log.
- **De-identify before the data reaches the AI agent** (the agent works on pseudonymised data); data stays on approved government servers; access is least-privilege and read-only; compliance with health-data regulations.

#### (f) Narrative structure and slide titles of the weekly briefing

**Narrative arc:**
- **Beginning (setup and conflict):** the situation this week. Cases are rising and concentrated, and hospitals are under pressure.
- **Middle (develop):** why: rain, larva hotspots and spreading clusters; what happens if we do nothing.
- **End (resolution and call to action):** targeted actions and the decisions needed from the Mayor today.
- Use **Bing–Bang–Bongo**: the summary slide states the ask first, and the final slide repeats it.

**Slide titles (horizontal logic: reading only the titles tells the story):**

| # | Slide title (action title) | Visual |
|---|---------------------------|--------|
| 1 | **"Cases rose 35% this week; acting now in 4 wards can stop the surge"** | Executive summary: 3 KPI tiles plus 3 bullet actions |
| 2 | **"Cases have risen for 3 straight weeks, following heavy rain in late July"** | 7-day-average line with aligned rainfall panel and annotation |
| 3 | **"Four wards (12, 17, 23, 34) account for 40% of new cases"** | Choropleth map plus sorted bar of top wards (accent colour on the 4) |
| 4 | **"These same wards have the highest larva density in the city"** | Scatter of larva index vs. cases per 100k, 4 wards highlighted |
| 5 | **"Two linked clusters, around a market and a school in Ward 17, are still growing"** | Cluster network graph (growing clusters in accent, others grey) |
| 6 | **"Two hospitals are above 90% bed capacity and may be full within a week"** | Horizontal bar of occupancy with 90% reference line |
| 7 | **"Decisions today: redirect field teams, add 80 beds and launch ward-level alerts"** | Call to action: 3 decisions, owner, timeline, expected impact |

![Weekly briefing storyboard](images/s8_q18_briefing_storyboard.svg)

**Vertical logic:** on every slide, the chart, highlights and annotations prove the title (e.g. on slide 3, only the 4 named wards are coloured on the map and bars; all other wards are grey).

> **Overall:** One dataset serves two audiences with two different Big Ideas. Clean, focused visuals, a guarded agentic pipeline and a clear narrative turn daily dengue data into **public action** and **mayoral decisions**.
