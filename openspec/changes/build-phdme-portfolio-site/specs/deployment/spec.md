## ADDED Requirements

### Requirement: GitHub Pages Deployment
The site SHALL deploy as a static site on GitHub Pages from the master branch with no build system required.

#### Scenario: Site is deployed
- **WHEN** changes are pushed to the master branch
- **THEN** GitHub Pages serves the updated site
- **AND** all pages, charts, and assets load correctly without server-side processing

### Requirement: CDN-Based Dependencies
The site SHALL load all external libraries (Bootstrap, Plotly.js, highlight.js) from CDN with no local build or bundling step.

#### Scenario: Site loads external libraries
- **WHEN** a visitor opens the site
- **THEN** Bootstrap 5 CSS and JS load from CDN
- **AND** Plotly.js loads from CDN
- **AND** highlight.js loads from CDN for SQL/Python syntax highlighting
- **AND** no npm/yarn/webpack build step is required

### Requirement: Responsive Design
The site SHALL be responsive and readable on desktop, tablet, and mobile viewports.

#### Scenario: Visitor uses mobile device
- **WHEN** a visitor opens the site on a mobile device
- **THEN** the navigation collapses to a hamburger menu
- **AND** content sections stack vertically
- **AND** charts resize to fit the viewport
