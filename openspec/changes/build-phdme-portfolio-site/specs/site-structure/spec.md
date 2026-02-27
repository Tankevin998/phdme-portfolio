## ADDED Requirements

### Requirement: Single-Page Portfolio Layout
The site SHALL be a single-page portfolio (`index.html`) with anchor-based navigation covering: Home, Skills, Projects, Demos, and Contact sections.

#### Scenario: Visitor lands on the site
- **WHEN** a visitor opens the site URL
- **THEN** they see a Home section with PI and member introductions
- **AND** a navigation bar with links to each section
- **AND** 3 skill-category tiles (Data Pipeline, Database & Querying, Visualization & Dashboards)

#### Scenario: Visitor navigates between sections
- **WHEN** a visitor clicks a navigation link
- **THEN** the page smooth-scrolls to the corresponding section

### Requirement: Skills Matrix Section
The site SHALL display a skill matrix mapping Helin Wang's capabilities to the 3 target JD requirements (Required, Preferred, Evidence links).

#### Scenario: Visitor views skills section
- **WHEN** a visitor scrolls to the Skills section
- **THEN** they see a table or grid showing skills (SQL, ETL, Excel VBA, Tableau, GIS, Python, etc.)
- **AND** each skill shows its relevance to each JD (Required/Preferred)
- **AND** skills link to corresponding project evidence on the same page

### Requirement: Projects Section
The site SHALL present 4 portfolio projects: ETL Pipeline, Metrics Database, Dashboards, and Spatial Visualizations, each with a problem-approach-result narrative.

#### Scenario: Visitor views a project card
- **WHEN** a visitor scrolls to the Projects section
- **THEN** they see 4 project cards with titles, short descriptions, and key technologies used
- **AND** each card links to the corresponding demo/artifact on the page

### Requirement: Contact Section
The site SHALL include a Contact section with Helin Wang's links and a concise pitch.

#### Scenario: Visitor wants to connect
- **WHEN** a visitor scrolls to the Contact section
- **THEN** they see relevant contact links (email, LinkedIn, GitHub)
- **AND** a short summary statement tailored to data analyst roles
