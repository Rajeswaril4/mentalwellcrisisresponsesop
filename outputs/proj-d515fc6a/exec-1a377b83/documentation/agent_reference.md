# Agent reference (generated)

## Requirements Analyst (`requirements_analyst`, task `requirements`)

- Depends on: nothing
- Responsibility: Identify functional and non-functional requirements
- Responsibility: Identify missing information and assumptions
- Responsibility: Create acceptance criteria
- Responsibility: Produce requirements_traceability.md
- Output schema: `functional:list[dict], non_functional:list[dict], assumptions:list[str], missing_information:list[str], acceptance_criteria:list[dict], traceability_file:str`

## Research and Evidence Agent (`research_evidence`, task `research`)

- Depends on: nothing
- Responsibility: Load authoritative sources from the curated registry (never invents citations)
- Responsibility: Record title, organisation, date, provision, URL
- Responsibility: Distinguish verified facts from recommendations/assumptions
- Responsibility: Flag unverified, incomplete or conflicting sources
- Output schema: `sources:list[dict], classification:dict, flags:list[dict], verified_count:int`

## SOP Architect (`sop_architect`, task `architect`)

- Depends on: requirements, research
- Responsibility: Design chapter structure
- Responsibility: Define decision points and escalation pathways
- Responsibility: Define responsibilities and role boundaries
- Responsibility: Include documentation and handoff
- Output schema: `chapters:list[dict]`

## Content Generation Agent (`content_generation`, task `generation`)

- Depends on: architect, research
- Responsibility: Generate SOP chapters from approved structure and research
- Responsibility: Follow one consistent template
- Responsibility: Attach source references
- Responsibility: Generate checklists and decision tables
- Output schema: `chapters:list[dict], chapter_files:list[str]`

## Risk and Safety Agent (`risk_safety`, task `safety`)

- Depends on: generation
- Responsibility: Detect unsafe/ambiguous instructions
- Responsibility: Check escalation and uncertainty paths
- Responsibility: Check privacy risks and clinical/diagnostic claims
- Responsibility: Ensure human oversight for high-risk decisions
- Output schema: `findings:list[dict], critical_count:int, major_count:int, passed:bool`

## Validation Agent (`validation`, task `validation`)

- Depends on: architect, generation, safety, research
- Responsibility: Validate each chapter against the rubric
- Responsibility: Verify citation traceability
- Responsibility: Check completeness and contradictions
- Responsibility: Return actionable feedback for failed sections
- Output schema: `passed:bool, chapter_results:list[dict], citation_trace:dict, unverified_sources:list[str]`

## QA and Testing Agent (`qa_testing`, task `qa`)

- Depends on: validation
- Responsibility: Run the automated unit/integration/e2e test suite
- Responsibility: Produce the test report
- Output schema: `status:str, tests_run:int, summary:str, report_file:str`

## Documentation Agent (`documentation`, task `documentation`)

- Depends on: validation, generation, research
- Responsibility: Assemble the final SOP document (Markdown, JSON, PDF)
- Responsibility: Generate operator manual, developer manual, architecture, agent reference, and testing docs
- Responsibility: Document responsibilities, inputs and outputs of every agent
- Output schema: `files:list[str]`

## Release Manager (`release_manager`, task `release`)

- Depends on: requirements, generation, safety, validation, qa, documentation
- Responsibility: Verify acceptance criteria and deliverables
- Responsibility: Check test results and safety findings
- Responsibility: Generate the release report
- Responsibility: Block release if a critical check fails
- Output schema: `release_approved:bool, checks:list[dict]`
