# Change: Build PHDME Data Portfolio Website

## Why
Replace the sample Code-as-Policies research site with a data analysis portfolio for Helin Wang, showcasing data processing, database design, and visualization skills using the PHDME robotics PDE dataset. The portfolio is tailored to demonstrate fit for 3 Amazon data analyst roles (Business Analyst PLEX, PLEX-PPT, and Location Analyst).

## What Changes
- **Replace** `index.html` with a multi-section portfolio page
- **Replace** `css/app.css` with portfolio-appropriate styles
- **Replace** `js/app.js` with portfolio interactivity (navigation, chart rendering)
- **Add** pre-generated visualization assets (Plotly HTML exports, PNG heatmaps) from the `string_v3_derivatives` dataset
- **Add** a Python pre-processing script (`scripts/generate_assets.py`) that reads `.npy` data and exports JSON summaries + chart HTML for embedding
- **Remove** old content (`codegen/`, `prompts/`, `videos/`, `anonymous.html`)

### Website sections (from Job_descriptions.md Section 4):
1. **Home** - PI + member intro, 3 skill tiles
2. **Skills** - Skill matrix mapped to JDs
3. **Projects** - 4 portfolio projects (ETL Pipeline, Metrics DB, Dashboards, Spatial Viz)
4. **Artifacts/Demos** - Embedded interactive Plotly charts + SQL examples
5. **Contact** - Links and role-specific pitch

### Data used for portfolio demos:
- **Source**: `d:/Code/PI_DM_TB/data/string_v3_derivatives/` (11,000 samples of 1D wave equation derivative data, 4 channels x 64x64 grids, 1.4 GB)
- **Channels**: `p_field` (∂u/∂t initial), `full_p` (∂u/∂t evolution), `q_field` (∂u/∂x initial), `full_q` (∂u/∂x evolution)
- Pre-process into lightweight JSON/HTML artifacts for GitHub Pages embedding

## Impact
- Affected specs: None (greenfield — all new)
- Affected code: All files replaced or added
- **BREAKING**: Entire site content is replaced (old research paper site removed)
- Hosting: Remains GitHub Pages static site, no server-side code
