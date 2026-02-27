## Context
This is a greenfield replacement of an existing static research site. The new site must:
- Remain a static site deployable on GitHub Pages (no server-side code at runtime)
- Showcase data processing, SQL, and visualization skills using real PDE data
- Include interactive charts despite being a static site
- Be tailored toward Amazon data analyst roles

Stakeholders: Helin Wang (portfolio owner), Kaiyuan Tan (PI)

## Goals / Non-Goals
**Goals:**
- Single-page portfolio with smooth section navigation
- Interactive Plotly.js charts embedded directly (no iframe to external services)
- Pre-computed data summaries in JSON (small files, fast loading)
- Skill matrix visually mapping capabilities to JD requirements
- SQL examples with syntax-highlighted code blocks
- ETL pipeline diagram (SVG or CSS-based)
- Spatial/thematic heatmaps of PDE data (error, uncertainty, energy)

**Non-Goals:**
- No live database or API backend
- No Tableau/QuickSight integration (describe portability but implement in Plotly.js)
- No Excel VBA demo on the site (screenshot + description only)
- No user authentication or dynamic data input

## Decisions

### Decision 1: Static site with pre-generated assets
- **What**: Use a Python script (`scripts/generate_assets.py`) to pre-process `.npy` data into small JSON files + Plotly HTML fragments, then embed them in the static site
- **Why**: GitHub Pages only serves static files; pre-generation keeps the site fast and simple
- **Alternatives considered**:
  - Streamlit/Dash app (requires server hosting — rejected, violates static constraint)
  - Observable notebooks (adds dependency, harder to customize — rejected)

### Decision 2: Single-page layout with anchor navigation
- **What**: One `index.html` with sections linked by anchor IDs, smooth scroll
- **Why**: Simpler than multi-page, portfolio sites work well as single-page, matches reference site pattern
- **Alternatives considered**:
  - Multi-page site (adds complexity, navigation overhead — rejected for v1)

### Decision 3: Plotly.js via CDN for interactive charts
- **What**: Load Plotly.js from CDN, render charts from inline JSON data
- **Why**: No build system needed, interactive hover/zoom/filter, industry-recognizable tool
- **Alternatives considered**:
  - D3.js (more work, less recognizable to recruiters — rejected)
  - Static PNG images only (loses interactivity — rejected)
  - Chart.js (less suited for scientific heatmaps — rejected)

### Decision 4: Bootstrap 5 + minimal custom CSS
- **What**: Keep Bootstrap 5 from CDN, write a clean custom stylesheet
- **Why**: Already used in reference site, well-known, responsive out of the box
- **Alternatives considered**:
  - Tailwind (requires build system — rejected)

### Decision 5: highlight.js for SQL code examples
- **What**: Keep highlight.js from CDN for syntax highlighting SQL and Python blocks
- **Why**: Already in the reference site, lightweight, supports SQL + Python

## Risks / Trade-offs
- **Risk**: Large Plotly.js bundle (~3.5 MB) increases initial load
  - Mitigation: Load async, show loading indicators, keep chart count reasonable (4-6 charts)
- **Risk**: Pre-generated JSON could become stale if data changes
  - Mitigation: Document regeneration command in README
- **Risk**: GitHub Pages has 1 GB size limit for repos
  - Mitigation: Only include pre-computed summaries (KB-sized JSON), not raw `.npy` data

## Open Questions
- Should the site URL/repo name change from `code-as-policies.github.io`?
  - For now: proceed with existing repo, can rename later
- Should we include downloadable PDF "report packs"?
  - Defer to v2; focus on web-native content first
