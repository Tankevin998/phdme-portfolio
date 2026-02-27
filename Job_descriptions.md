# Helin Wang — Data / Database / Visualization Skills Extracted from 3 Target JDs (Amazon) + How to Prove Them with PHDME “Robotics PDE Complex Data”

PI: **Kaiyuan Tan** (Ph.D. candidate) — https://tankevin998.github.io/  
Member: **Helin Wang** — data processing & analysis lead (portfolio focus for these roles)

> Purpose of this file:  
> 1) Extract **data processing / database / visualization** requirements from the 3 job descriptions.  
> 2) Convert each requirement into **portfolio “proof” artifacts** built around PHDME’s robotics PDE spatio‑temporal datasets.  
> 3) Provide **website content + feature hints** so an AI coding agent can implement the site.

---

## 0) Skill Overlap Snapshot (what shows up repeatedly)

### Must‑have “core” skills across roles
- **SQL and/or ETL** (data extraction, transformation, building repeatable pipelines)
- **Large dataset handling** (scale + data quality)
- **Reporting / stakeholder-ready outputs** (executive summaries, action plans)
- **Visualization** (Tableau / QuickSight / maps & thematic visualizations)
- **Automation** (Excel VBA, ETL automation, workflow optimization)

### Role-specific “differentiators”
- **PLEX / PPT roles**: heavy **Excel (advanced)** + **VBA macros**, self‑service SQL for day‑to‑day data needs, “pull disparate data sources together”, operational cadence & planning tools.
- **Location Analyst**: **GIS tools (ArcGIS/QGIS)** + demographic datasets + **geospatial analytics**, thematic maps, location modeling/forecasting; mentions **Python/SQL/Alteryx/QuickSight** explicitly.

---

## 1) JD #1 — Business Analyst, Production Planning, PLEX (Job ID: 3178621)
Source: https://amazon.jobs/en/jobs/3178621/business-analyst-production-planning-plex

### Data processing / database / visualization skills explicitly required
**Basic qualifications**
- **Complex Excel VBA macros** (2+ years)  
- **SQL or ETL experience**  
- **Define requirements + use data/metrics to draw business insights**

**Preferred**
- **Tableau**  
- **Very large datasets**

### “What Amazon is really asking for” (translated)
- You can **automate recurring planning/reporting** (Excel/VBA) and reduce manual effort/errors.
- You can **pull/clean/join** multi-source operational data (SQL + ETL), produce **metrics**, and translate them into action plans.
- You can scale your analysis to **big data volumes** and visualize in a decision-friendly way (Tableau).

### PHDME-to-JD proof ideas (how Helin can demonstrate fit)
Build these artifacts on robotics PDE data; phrase them in operations terms:
1. **ETL pipeline for PDE simulation runs**
   - Ingest raw simulation outputs (multi-run, multi-seed, multi-grid) → standardized “analytics-ready” tables.
   - Add a **data quality layer**: schema validation, missing checks, outlier flags, reproducible run IDs.
2. **SQL-first “metrics layer”**
   - Design a relational schema: `runs`, `timesteps`, `spatial_grid`, `predictions`, `uncertainty`, `errors`, `energy_diagnostics`.
   - Provide example SQL queries:
     - coverage/calibration by scenario,
     - top failure modes,
     - run-to-run performance comparisons.
3. **Tableau/BI dashboard**
   - KPI tiles: MSE, coverage, calibration gap, energy drift, runtime, failure rate.
   - Drilldowns: scenario → run → time window → spatial slice.
4. **Excel VBA automation (portfolio-ready)**
   - A workbook that refreshes data extracts, regenerates summary tables/pivots, exports a “weekly planning” report PDF.
   - Treat each “week” as a batch of simulation runs; output: “exceptions”, “risk flags”, “recommended actions”.

**Resume/website keywords to include**
- Excel VBA, Advanced Excel, SQL, ETL, Tableau, large datasets, requirements gathering, KPI reporting, automation, data quality.

---

## 2) JD #2 — Business Analyst, PLEX‑PPT (Job ID: 3178620)
Source: https://amazon.jobs/en/jobs/3178620/business-analyst-plex-ppt

### Data processing / database / visualization skills explicitly required
**Basic qualifications**
- **Complex Excel VBA macros** (2+ years)
- **SQL or ETL experience**
- Experience defining requirements and using data/metrics for insights
- Mentions comfort with **advanced Excel functions**, and “beginning to learn and utilize **SQL queries**” for self-sufficient data needs (in the description)
- Preferred: **Tableau**, **very large datasets**

### “What Amazon is really asking for” (translated)
- Be the person who can **self-serve data** and quickly answer “what changed / why” questions.
- Combine “disparate information from multiple sources” into an **operational narrative**.
- Maintain consistency: troubleshoot data/tool issues, be a reliable “go-to” for peers.

### PHDME-to-JD proof ideas (how Helin can demonstrate fit)
1. **Multi-source data integration story**
   - “Disparate sources” in PHDME: simulation configs, raw states, learned model outputs, uncertainty estimates, evaluation logs, hardware/runtime logs.
   - Deliverable: a unified “truth table” keyed by `run_id` that prevents mismatched configs.
2. **Self-service query cookbook**
   - Publish a “Top 15 SQL queries I use daily” page:
     - error distributions by scenario,
     - rolling-window metrics,
     - identify bottlenecks (slow runs, high memory usage),
     - anomaly detection for sudden metric spikes.
3. **Excel advanced + VBA**
   - Show advanced formulas (Power Query, pivots, dynamic arrays) and VBA macros that:
     - ingest new runs,
     - refresh pivots/charts,
     - export a standardized report pack,
     - highlight exceptions.
4. **Tableau/QuickSight mirror dashboards**
   - Even if you build in Python/Plotly on the site, explain you can port the same model to Tableau/QuickSight.

**Resume/website keywords to include**
- Advanced Excel, Excel VBA, SQL querying, ETL, data integration, large datasets, reporting cadence, troubleshooting, stakeholder-ready insights, Tableau.

---

## 3) JD #3 — Location Analyst, WWGS Growth & Development (Job ID: 3169654)
Source: https://amazon.jobs/en/jobs/3169654/location-analyst-wwgs-growth-development

### Data processing / database / visualization skills explicitly required
**Key responsibilities**
- **Develop/maintain demographic datasets** and **geospatial tools**
- **Site screening analyses** + comprehensive reporting
- **Advanced statistical methods** + **GIS software**
- **Thematic maps** + **data visualizations** for spatial insights
- **Audit data for accuracy/consistency**
- Build/maintain **tracking systems**, **historical databases**, and reporting frameworks
- **Automation / workflow optimization using ETL tools**

**Basic qualifications**
- Tooling: at least one of **Python, SQL, Alteryx, Amazon QuickSight** (or similar)
- **Advanced GIS** proficiency (ArcGIS / QGIS)
- **Data modeling** experience

**Preferred**
- R/Stata/Python or other statistical software
- Big data / BI environments
- Demographic analysis + market research methods

### “What Amazon is really asking for” (translated)
- You can own an end-to-end **data product**: dataset → model → visualization → executive recommendation.
- You can build and maintain **geospatial analytics** with rigorous QA.
- You can communicate spatial/statistical findings clearly.

### PHDME-to-JD proof ideas (how Helin can demonstrate fit)
Even though PHDME is robotics PDE (not retail), the data is inherently spatial—use that:
1. **GIS-style “spatial intelligence” portfolio**
   - Treat the PDE grid as a “map”: (x, y) cells or 1D string positions.
   - Create “thematic maps” of:
     - error hot spots,
     - uncertainty heatmaps,
     - energy drift regions,
     - calibration by region/time.
   - Implement with Plotly heatmaps, deck.gl, or Leaflet-style UI (even if it’s not literally geographic).
2. **Historical database + tracking system**
   - Build a “Run Registry” (metadata catalog):
     - scenario, PDE params, training config, code commit hash, dataset version, evaluation metrics, owner.
   - Add audit logs: who ingested, when, validation pass/fail.
3. **Automation**
   - One-click pipeline: new runs → ETL → QA → update dashboards → publish report.
4. **QuickSight/BI readiness**
   - Provide a star schema / wide table extract designed for BI tools:
     - fact tables for metrics and forecasts,
     - dimension tables for scenario/run/model version.
5. **Statistical modeling narrative**
   - Highlight uncertainty + forecasting rigor (coverage, calibration, CRPS) as the analog of “site performance forecasting”.

**Resume/website keywords to include**
- Python, SQL, Alteryx, QuickSight, ETL automation, data modeling, GIS (ArcGIS/QGIS), thematic mapping, spatial analytics, data quality auditing, dashboards, executive reporting.

---

## 4) Portfolio-to-Website Implementation Hints (what the AI agent should build)

### Recommended website IA (information architecture)
1. **Home**
   - Short PI + member intro (Kaiyuan + Helin)
   - 3 tiles: “Data Pipeline”, “Database & Querying”, “Visualization & Dashboards”
2. **Helin — Skills**
   - Skill matrix mapped to the 3 JDs (Required / Preferred / Evidence links)
3. **Projects**
   - **Project A: Robotics PDE Data Pipeline (ETL + QA)**
   - **Project B: PHDME Metrics Database (SQL + schema)**
   - **Project C: Dashboards (Tableau/QuickSight-style)**
   - **Project D: Spatial/Thematic Visualizations (GIS-like)**
4. **Case Studies (STAR-style)**
   - 2–3 stories written as: Problem → Approach → Result → What I automated
5. **Artifacts / Demos**
   - Embedded interactive charts (Plotly) + downloadable “report packs” (PDF) + screenshots of Excel VBA tool
6. **Contact**
   - Links + concise pitch tailored to each role

### Concrete content blocks to include (copy-ready)
- **“What I own end-to-end”**: ingestion → transformation → validation → storage → querying → visualization → reporting.
- **“How I scale”**: partitioning, incremental loads, caching, columnar formats, and metric pre-aggregation.
- **“Data quality”**: automated schema checks, anomaly flags, reproducible run IDs, audit logs.
- **“Automation”**: VBA or Python scripts that reduce manual work and guarantee consistent outputs.

### Visual elements that directly map to JDs
- **Tableau/QuickSight-like dashboard page** (even if implemented in Plotly/Dash/Streamlit):
  - KPI cards + filters + drilldowns.
- **SQL query panel**: show sample queries and outputs.
- **ETL DAG diagram**: a simple pipeline graphic.
- **Thematic spatial maps**: heatmaps/contours over the PDE grid.

---

## 5) “Show Helin is suitable” — How to phrase PHDME work in Amazon language

Use operational, decision-support framing:
- “Built automated ETL pipelines that transform raw spatio-temporal robotics simulation outputs into analytics-ready datasets with QA gates and audit logs.”
- “Designed a metrics database and SQL query layer to self-serve recurring leadership questions and enable rapid deep-dives.”
- “Developed dashboards (Tableau/QuickSight-style) with KPI definitions, drilldowns, and exception flags to drive timely decisions.”
- “Created spatial/thematic visualizations (GIS-like) to identify high-risk regions (error/uncertainty hotspots) and improve forecasting reliability.”
- “Automated recurring report packs via Excel VBA/Python to reduce manual effort and standardize weekly planning outputs.”

---

## 6) Optional: “Evidence checklist” (what to build before applying)
- [ ] Screenshot/video of an **Excel VBA** macro that refreshes a report pack
- [ ] Public **SQL schema** + 10–15 example queries
- [ ] A live **dashboard** page (filters + drilldowns)
- [ ] A **data quality** page showing validation rules + how anomalies are handled
- [ ] A “**large dataset**” note: dataset sizes, partition strategy, and runtimes (sanitized)

---

## 7) Source JDs (for reference)
- JD #1: https://amazon.jobs/en/jobs/3178621/business-analyst-production-planning-plex  
- JD #2: https://amazon.jobs/en/jobs/3178620/business-analyst-plex-ppt  
- JD #3: https://amazon.jobs/en/jobs/3169654/location-analyst-wwgs-growth-development  
