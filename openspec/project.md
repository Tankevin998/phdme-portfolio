# Project Context

## Purpose
Data analysis portfolio website for the PHDME project (Physics-informed Diffusion Models). The site showcases Helin Wang's data processing, database design, and visualization skills using robotics PDE spatio-temporal datasets, tailored toward Amazon data analyst roles.

PI: **Kaiyuan Tan** (Ph.D. candidate, Vanderbilt University) — https://tankevin998.github.io/
Data Processing & Analysis Lead: **Helin Wang**

## Tech Stack
- **HTML5** - Single-page portfolio (`index.html`)
- **CSS** - Bootstrap 5.0.2 (CDN), custom styles in `css/app.css`
- **JavaScript** - Plotly.js (CDN) for interactive charts, highlight.js 11.6.0 (CDN) for SQL/Python syntax highlighting, vanilla JS for navigation
- **Fonts** - Lato (Google Fonts)
- **Hosting** - GitHub Pages (static site)
- **Data** - Pre-generated JSON assets from `string_v3_derivatives` dataset (1D wave equation, 11K samples, 4 channels x 64x64 grids)

## Project Conventions

### Code Style
- HTML uses 4-space indentation
- JavaScript uses vanilla JS (no jQuery)
- CSS organized with custom properties after Bootstrap overrides

### Architecture Patterns
- Static site architecture (no build system)
- CDN-based dependencies (Bootstrap, Plotly.js, highlight.js)
- Pre-generated JSON data assets in `data/` directory
- Python pre-processing script in `scripts/` directory
- Content organized by section:
  - `data/` - Pre-computed JSON summaries and chart data
  - `img/` - Static images
  - `scripts/` - Python data pre-processing tools
  - `css/` - Custom stylesheets
  - `js/` - Site interactivity

### Testing Strategy
No automated testing - static portfolio site. Manual verification of chart rendering and responsive layout.

### Git Workflow
- Single `master` branch
- Direct commits to master
- GitHub Pages deployment from master branch

## Domain Context
- **PHDME**: Physics-informed Diffusion Models Toolbox for training diffusion models with physics constraints
- **Dataset**: `string_v3_derivatives` — 1D wave equation derivative data
  - 4 channels: p_field (∂u/∂t initial), full_p (∂u/∂t evolution), q_field (∂u/∂x initial), full_q (∂u/∂x evolution)
  - 64x64 spatiotemporal grids, globally normalized to [-1, 1]
  - 10,000 training + 1,000 validation samples
- **Portfolio focus**: ETL pipelines, SQL/database design, dashboard visualization, spatial/thematic analytics

## Important Constraints
- Must remain a static site (no server-side rendering)
- Must work on GitHub Pages (no custom server configuration)
- All chart data must be pre-generated JSON (no runtime data fetching from external APIs)
- Plotly.js loaded via CDN (no npm build step)

## External Dependencies
- **Plotly.js** - Interactive chart library (CDN)
- **Bootstrap 5** - CSS framework (CDN)
- **highlight.js** - Syntax highlighting (CDN)
- **NumPy** - Used by `scripts/generate_assets.py` to read `.npy` data (dev dependency only)
