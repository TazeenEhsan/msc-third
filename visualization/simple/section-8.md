# Section 8: Synthesis, Comprehensive Design Question

## Q18. [Design] [7 Marks]

> **Draw in the exam?** **Strongly recommended:** a small dashboard sketch in (c) and a pipeline sketch in (d). Keep both simple.

**Scenario:** A city corporation in Dhaka wants **(1) a public dengue dashboard for citizens** and **(2) a weekly briefing for the Mayor**. Data available: **daily cases by ward, hospital bed occupancy, larva survey results by ward, rainfall, and a network of linked case clusters** (patients connected by shared locations). The city also wants an **AI agent that refreshes the dashboard daily and drafts the weekly briefing**.

**Question:** Propose a complete solution covering the six parts below.

*(The scenario gives no numbers. All numbers and ward names below are assumed examples.)*

> **Time tip:** six parts share only 7 marks, about 1 mark each. Write **short answers for all six** instead of a long answer for two or three.

---

### a) Audience analysis and a Big Idea for each audience (public vs. Mayor)

#### Ans

| | Public | Mayor |
|---|---|---|
| **Who** | Citizens, mostly on mobile, not data experts | Busy decision-maker |
| **Needs to know** | Is my ward at risk? What should I do? | Where is the problem? Where should resources go? |
| **Format** | Simple daily dashboard in Bangla and English | Short weekly briefing |

**Big Idea for the public:** "Dengue cases are rising in your area. Remove standing water today and see a doctor early if you have a fever."

**Big Idea for the Mayor:** "Cases rose 35% this week, mainly in four wards. Sending mosquito-control teams there now can stop the increase."

#### Explanation / exam prep

- **Big Idea** = **one sentence** that says what is happening and what to do.
- **Main difference:** the public needs **personal action**, the Mayor needs a **decision**.

---

### b) Chart choices for each data type, including a map and a graph visualization of case clusters

#### Ans

| Data | Chart | Reason |
|---|---|---|
| **Daily cases (trend)** | Line chart with 7-day average | Shows increase or decrease clearly |
| **Cases by ward** | **Ward map**, darker = more cases per 100,000 people | Shows where the problem is |
| **Hospital bed occupancy** | Horizontal bar chart with a 90% line | Shows which hospitals are nearly full |
| **Larva survey by ward** | Second map, or a scatter plot of larva vs cases | Shows mosquito breeding areas and their link to cases |
| **Rainfall** | Column chart above the case line, with the same dates | Shows whether cases rise after rain |
| **Linked case clusters** | **Node-link graph**; growing clusters in orange, others in grey | Shows which locations connect the patients |

#### Explanation / exam prep

- The question specially asks for a **map** and a **graph**. Do not miss these two.
- **Why "per 100,000 people"?** A ward with more people naturally has more cases, so raw numbers would be unfair.
- **Why not put rain and cases on one chart with two axes?** Dual axes can mislead. Two charts, one above the other, are safer.

![Case cluster network](../images/s8_q18_case_clusters.svg)

---

### c) Decluttering and focus strategy for the dashboard

#### Ans

**Decluttering:**
- Remove borders, heavy gridlines, 3D effects and unnecessary decimals.
- Use direct labels instead of legends.
- Show only about six visuals on one screen, with white space between them.

**Focus:**
- Use grey for normal data and **orange only for high-risk wards and nearly full hospitals**.
- Use action titles, such as "Cases have risen for 3 weeks".
- Put the most important information at the top-left.
- Add a clear "**What you should do**" section for citizens.

**Dashboard sketch (public):**

```
┌────────────────────────────────────────────────┐
│ Dengue is rising: protect your home today      │
├──────────────┬────────────────┬────────────────┤
│ New cases    │ Cases per 100k │ Beds available │
├──────────────┴───────┬────────┴────────────────┤
│                      │  Case trend (line)      │
│   WARD MAP           ├─────────────────────────┤
│   (dark = high risk) │  Hospital beds (bars)   │
├──────────────────────┴─────────────────────────┤
│ What you should do: 1. Remove standing water   │
│ 2. Use a mosquito net  3. See a doctor early   │
└────────────────────────────────────────────────┘
```

#### Explanation / exam prep

- **Two steps:** first **remove** (declutter), then **highlight** (focus).
- Finally, use the "Where are your eyes drawn?" test. The eyes should go to the headline or the high-risk wards.

![Public dengue dashboard](../images/s8_q18_public_dashboard.svg)

---

### d) The agentic pipeline and the skills it should use

#### Ans

```
Collect ─▶ Clean ─▶ Analyse ─▶ Create charts ─▶ Check ─┬─▶ Public dashboard (daily)
 (MCP)                                                  │
                                                        └─▶ Human review ─▶ Mayor's
                                                                      briefing (weekly)
```

1. **Collect:** get new case, hospital, larva and rainfall data every day through MCP connectors.
2. **Clean:** remove duplicates and find missing data.
3. **Analyse:** calculate rates, trends, high-risk wards and growing clusters.
4. **Create charts:** update the dashboard and draft the briefing.
5. **Check:** verify the numbers, charts and privacy.
6. **Publish:** update the public dashboard daily. A human expert reviews the weekly briefing before it goes to the Mayor.

**Skills used:** data-quality skill, dashboard/visualization skill, map skill, graph skill, storytelling/briefing skill and privacy skill.

#### Explanation / exam prep

- **Memory order:** Collect → Clean → Analyse → Create → Check → Publish.
- **Match each skill to a step:** data quality = clean, map and graph = create, storytelling = briefing, privacy = check.

![Agentic pipeline](../images/s8_q18_agent_pipeline.svg)

---

### e) Guardrails for accuracy, misleading visuals and patient privacy

#### Ans

**Accuracy:**
- Match the totals with official health department numbers.
- Show the update time and mark recent data as provisional.
- Stop publication and alert a human if there is a sudden unusual change.

**Misleading visuals:**
- Start bar charts at zero.
- Use cases per 100,000 people on maps, not raw counts.
- Keep the same colour scale every week, and avoid 3D and dual axes.

**Patient privacy:**
- Never show names, phone numbers or exact addresses.
- Show only ward-level data to the public, and hide very small numbers (for example, "fewer than 5").
- Show the patient network only to authorised health staff, with anonymous IDs.

#### Explanation / exam prep

- The question gives **three headings**. Use them exactly.
- **Why hide small numbers?** If a ward has only 1 case, neighbours may guess who the patient is.
- **Why "provisional"?** Hospitals may report late, so the latest days can look lower than they really are.

---

### f) The narrative structure and slide titles of the weekly briefing

#### Ans

**Narrative structure:**
- **Beginning:** cases are rising this week.
- **Middle:** the reasons and risks: rain, larva, clusters and hospital pressure.
- **End:** the decisions needed from the Mayor.

**Slide titles:**
1. "Cases rose 35% this week; action in four wards can stop the increase"
2. "Cases have increased for three weeks after heavy rain"
3. "Four wards have 40% of all new cases"
4. "These wards also have the highest larva levels"
5. "Two linked clusters are still growing"
6. "Two hospitals are above 90% bed capacity"
7. "Decision today: send control teams, add beds and warn the high-risk wards"

Reading only the titles gives the complete story, so the briefing passes the **horizontal logic** test.

#### Explanation / exam prep

- **Pattern to remember:** summary → trend → where → why → clusters → hospitals → decision.
- Each slide uses one chart from part (b), so you do not need new ideas here.
- If time is short, write **5 titles** and keep the first and the last.

![Weekly briefing storyboard](../images/s8_q18_briefing_storyboard.svg)
