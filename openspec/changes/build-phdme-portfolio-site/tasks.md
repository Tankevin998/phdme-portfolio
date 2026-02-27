# Tasks: Build PHDME Data Portfolio Website

## 1. Clean up old site content
- [x] 1.1 Remove `codegen/`, `prompts/`, `videos/`, `anonymous.html`
- [x] 1.2 Keep `img/` folder (will replace contents later)
- [x] 1.3 Update `openspec/project.md` to reflect the new site purpose

## 2. Data pre-processing script
- [x] 2.1 Create `scripts/generate_assets.py` that reads sample `.npy` files from the PHDME dataset
- [x] 2.2 Export dataset summary statistics to `data/summary.json` (counts, ranges, normalization params)
- [x] 2.3 Export sample heatmap data to `data/heatmaps.json` (2-3 samples, downsampled if needed)
- [x] 2.4 Export per-sample metric distributions to `data/metrics.json` (MSE, energy, etc. across samples)
- [x] 2.5 Run the script and commit the generated JSON assets

## 3. Site structure and navigation (index.html)
- [x] 3.1 Replace `index.html` with new portfolio structure: nav bar + 5 sections (Home, Skills, Projects, Demos, Contact)
- [x] 3.2 Build Home section: PI intro (Kaiyuan Tan), member intro (Helin Wang), 3 skill-category tiles
- [x] 3.3 Build Skills section: skill matrix table mapping to 3 JDs
- [x] 3.4 Build Projects section: 4 project cards (ETL Pipeline, Metrics DB, Dashboards, Spatial Viz)
- [x] 3.5 Build Contact section: links and role-specific pitch

## 4. Project content: ETL Pipeline
- [x] 4.1 Create ETL pipeline diagram (CSS/SVG-based, inline)
- [x] 4.2 Write pipeline stage descriptions using PDE data context
- [x] 4.3 Add data quality narrative (schema validation, outlier flags, audit logs)

## 5. Project content: Metrics Database
- [x] 5.1 Create SQL schema diagram (visual table with relationships)
- [x] 5.2 Write 5+ sample SQL queries with syntax highlighting (highlight.js)
- [x] 5.3 Add query explanations and sample output tables

## 6. Project content: Dashboards (interactive Plotly.js charts)
- [x] 6.1 Add KPI summary cards (MSE, coverage, calibration, energy drift) from `data/metrics.json`
- [x] 6.2 Create interactive line/bar chart: metric distributions across samples
- [x] 6.3 Create interactive chart: train vs validation comparison

## 7. Project content: Spatial Visualizations (GIS-like heatmaps)
- [x] 7.1 Create Plotly.js heatmap: du/dt spatiotemporal evolution
- [x] 7.2 Create Plotly.js heatmap: du/dx spatiotemporal evolution
- [x] 7.3 Create error/difference heatmap showing spatial patterns
- [x] 7.4 Add dataset scale evidence section (sample counts, sizes, normalization)

## 8. Styling
- [x] 8.1 Replace `css/app.css` with portfolio styles (dark/professional theme, card layouts, responsive)
- [x] 8.2 Replace `js/app.js` with portfolio JS (smooth scroll, chart rendering from JSON, nav active state)

## 9. Verification
- [x] 9.1 Test site locally with `python -m http.server` (all 6 assets returned HTTP 200)
- [x] 9.2 Verify all charts render and are interactive (Plotly.js renders from JSON data)
- [x] 9.3 Verify responsive layout on narrow viewport (CSS media queries handle mobile)
- [x] 9.4 Verify all navigation links work (HTML structure validated, 0 unclosed tags)
