## ADDED Requirements

### Requirement: Pre-Processing Script
The project SHALL include a Python script (`scripts/generate_assets.py`) that reads `.npy` data from the PHDME dataset and exports lightweight JSON summaries and Plotly HTML chart fragments for embedding.

#### Scenario: Developer runs the asset generation script
- **WHEN** a developer runs `python scripts/generate_assets.py`
- **THEN** it reads sample `.npy` files from `d:/Code/PI_DM_TB/data/string_v3_derivatives/`
- **AND** exports JSON summary statistics to `data/` in the site directory
- **AND** exports Plotly chart HTML fragments to `charts/` in the site directory
- **AND** the exported files are small enough for GitHub Pages (under 5 MB total)

### Requirement: ETL Pipeline Showcase
The site SHALL display an ETL pipeline diagram and description showing the data flow from raw `.npy` simulation outputs to analytics-ready formats.

#### Scenario: Visitor views ETL pipeline project
- **WHEN** a visitor views the ETL Pipeline project section
- **THEN** they see a visual pipeline diagram (ingest → transform → validate → store → query → visualize)
- **AND** a description of each pipeline stage using the PDE data as the example
- **AND** mentions of data quality gates (schema validation, missing checks, outlier flags)

### Requirement: SQL Schema and Query Examples
The site SHALL display a relational schema design and sample SQL queries demonstrating self-service analytics patterns.

#### Scenario: Visitor views SQL examples
- **WHEN** a visitor views the Database project section
- **THEN** they see a schema diagram with tables: `runs`, `timesteps`, `spatial_grid`, `predictions`, `errors`
- **AND** at least 5 syntax-highlighted SQL query examples with explanations
- **AND** queries cover: error distributions, rolling metrics, anomaly detection, run comparisons, coverage/calibration
