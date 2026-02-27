## ADDED Requirements

### Requirement: Interactive Dashboard Charts
The site SHALL embed interactive Plotly.js charts that demonstrate dashboard-style analytics with KPI cards and drilldown capability.

#### Scenario: Visitor interacts with dashboard
- **WHEN** a visitor views the Dashboards project section
- **THEN** they see KPI summary cards (MSE, coverage, calibration gap, energy drift)
- **AND** at least one interactive Plotly chart with hover tooltips and zoom
- **AND** the charts render from pre-computed JSON data (no server calls)

### Requirement: Spatial Heatmap Visualizations
The site SHALL display heatmap visualizations of the PDE spatiotemporal data, treating the 64x64 grid as a spatial field to demonstrate GIS-like analytical skills.

#### Scenario: Visitor views spatial visualizations
- **WHEN** a visitor views the Spatial Visualizations project section
- **THEN** they see at least 2 heatmaps (e.g., ∂u/∂t evolution, ∂u/∂x evolution)
- **AND** an error/uncertainty heatmap showing spatial patterns
- **AND** the visualizations are interactive (hover to see values, zoom)

### Requirement: Data Summary Statistics Display
The site SHALL show dataset-level summary statistics (sample counts, value ranges, normalization parameters) as evidence of large-dataset handling.

#### Scenario: Visitor sees data scale evidence
- **WHEN** a visitor views the data pipeline or dashboard section
- **THEN** they see key statistics: 11,000 samples, 4 channels, 64x64 grids, 1.4 GB total
- **AND** normalization ranges for each derivative type
- **AND** train/validation split information
