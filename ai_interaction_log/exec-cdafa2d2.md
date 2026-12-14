# AI interaction transcript: exec-cdafa2d2

12 model calls.

## #1 requirements / requirements  (mock mock-deterministic-v1)

tokens: 167 + 107  cost: $0.0000

**Prompt**

```
For the synthetic scenario 'UI Integration Campus' (University), list assumptions and missing information needed to write a crisis-response SOP. JSON keys: assumptions, missing_information (lists of strings).
```

**Response**

```
{"assumptions": ["All scenarios are synthetic; no real personal data is processed.", "A qualified human reviewer approves every SOP before operational use.", "Jurisdiction is 'UNSPECIFIED'; legal obligations are not asserted."], "missing_information": ["Organisation-specific response timeframes", "Approved risk-priority criteria from a qualified clinical reviewer", "Counsel-confirmed legal obligations for the jurisdiction"]}
```

## #2 research / research_summary  (mock mock-deterministic-v1)

tokens: 248 + 63  cost: $0.0000

**Prompt**

```
Classify each source as verified_fact, recommendation_pending_verification or assumption. Do not add sources. Sources: SRC-WHO-MHGAP: mhGAP Intervention Guide for mental, neurological and substance use disorders in non-specialized health settings, Version 2.0; SRC-WHO-PREVENT: Preventing suicide: a global imperative; SRC-SAMHSA-CRISIS: National Guidelines for Behavioral Health Crisis Care: Best Practice Toolkit; SRC-IN-MHCA2017: Mental Healthcare Act, 2017 (India). JSON key: classification (object mapping source_id to label).
```

**Response**

```
{"classification": {"SRC-IN-MHCA2017": "recommendation_pending_verification", "SRC-SAMHSA-CRISIS": "recommendation_pending_verification", "SRC-WHO-MHGAP": "recommendation_pending_verification", "SRC-WHO-PREVENT": "recommendation_pending_verification"}}
```

## #3 architect / architect  (mock mock-deterministic-v1)

tokens: 224 + 935  cost: $0.0000

**Prompt**

```
Design the chapter structure of a crisis-response SOP for 'UI Integration Campus' with roles ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Only use these source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. Chapters must include escalation, handoff, triage and privacy. JSON key: chapters (list of {id,title,purpose,roles,decision_points,escalation_paths,source_ids}).
```

**Response**

```
{"chapters": [{"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "purpose_scope", "purpose": "Purpose, Scope and Limitations for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Purpose, Scope and Limitations"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "roles", "purpose": "Roles and Responsibilities for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Roles and Responsibilities"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "recognition", "purpose": "Recognising and Reporting Concerns for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Recognising and Reporting Concerns"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "triage", "purpose": "Initial Triage and Risk-Level Decision Points for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Initial Triage and Risk-Level Decision Points"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "escalation", "purpose": "Escalation Pathways for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Escalation Pathways"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "handoff", "purpose": "Documentation and Handoff for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Documentation and Handoff"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "privacy", "purpose": "Privacy and Confidentiality for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Privacy and Confidentiality"}, {"decision_points": ["Escalate whenever uncertain"], "escalation_paths": ["Frontline staff member -> Wellbeing lead -> Senior designated responder"], "id": "review", "purpose": "Human Review, Training and Continuous Improvement for UI Integration Campus.", "roles": ["Frontline staff member", "Wellbeing lead", "Senior designated responder"], "source_ids": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS", "SRC-IN-MHCA2017"], "title": "Human Review, Training and Continuous Improvement"}]}
```

## #4 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 291 + 411  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Purpose, Scope and Limitations' (id purpose_scope) for 'UI Integration Campus'. Purpose: Purpose, Scope and Limitations for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Qualified reviewer sign-off recorded", "Scope and exclusions communicated to staff", "Jurisdiction recorded", "Legal sources confirmed by counsel"], "decision_table": [{"action": "Do not apply this SOP; refer to the designated human reviewer.", "condition": "Situation falls outside the stated scope", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "unknown"}, {"action": "Continue to the recognition procedure.", "condition": "Situation is within the stated scope", "escalate_to": "None", "human_decision_required": false, "risk_level": "low"}], "human_review_required": true, "jurisdiction_placeholders": ["[JURISDICTION-SPECIFIC LEGAL OBLIGATIONS: to be confirmed by counsel; none are asserted here]"], "purpose": "Define the purpose, scope and limits of this SOP for UI Integration Campus. It sets out operational steps for staff. It does not provide diagnosis or treatment guidance and it is not an emergency response service.", "references": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT"], "steps": [{"human_approval_required": true, "owner": "Wellbeing lead", "step": "Confirm the situations this SOP covers with the designated human reviewer."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Record the jurisdiction in which the SOP applies before first use."}, {"human_approval_required": false, "owner": "Frontline staff member", "step": "Tell all staff that this SOP supports, and never replaces, professional judgement."}, {"human_approval_required": true, "owner": "Senior designated responder", "step": "Publish the SOP only after qualified human review is recorded."}]}
```

## #5 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 287 + 361  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Roles and Responsibilities' (id roles) for 'UI Integration Campus'. Purpose: Roles and Responsibilities for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Each role has a named, trained holder", "Backup holders identified for each role", "Role boundaries communicated in writing"], "decision_table": [{"action": "Contact the named backup and inform the senior role holder.", "condition": "A role holder is unavailable", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "unknown"}, {"action": "Hand the task to the next role in the escalation path.", "condition": "Task exceeds a role's authority", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "moderate"}], "human_review_required": true, "jurisdiction_placeholders": [], "purpose": "Define who is responsible for each part of the procedure and where each role's boundaries lie.", "references": ["SRC-WHO-MHGAP"], "steps": [{"human_approval_required": false, "owner": "Frontline staff member", "step": "Frontline staff member reports concerns and records factual observations only."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Wellbeing lead reviews each report and decides the next procedural step."}, {"human_approval_required": true, "owner": "Senior designated responder", "step": "Senior designated responder holds final authority for high-risk escalation decisions."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "No role may make clinical judgements unless separately qualified and authorised."}]}
```

## #6 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 292 + 471  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Recognising and Reporting Concerns' (id recognition) for 'UI Integration Campus'. Purpose: Recognising and Reporting Concerns for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Observation recorded in factual terms", "Report made to the wellbeing lead", "Emergency procedure followed where immediate danger was reported"], "decision_table": [{"action": "Follow the emergency procedure; the designated human responder decides whether to contact emergency services.", "condition": "Immediate danger to life is reported or observed", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "high"}, {"action": "Record factual observations and notify the wellbeing lead.", "condition": "Concern raised with no indication of immediate danger", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "moderate"}, {"action": "Treat as urgent and escalate to the designated human responder.", "condition": "Unclear whether the situation is urgent", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "unknown"}], "human_review_required": true, "jurisdiction_placeholders": [], "purpose": "Describe how staff notice, record and report wellbeing concerns using factual, non-judgemental language.", "references": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT"], "steps": [{"human_approval_required": false, "owner": "Frontline staff member", "step": "Note what was seen or said, using the person's own words where possible."}, {"human_approval_required": false, "owner": "Frontline staff member", "step": "Use organisation-approved wording when checking in with the person."}, {"human_approval_required": false, "owner": "Frontline staff member", "step": "Report the concern to Wellbeing lead [PLACEHOLDER: timeframe to be defined by qualified reviewer]."}, {"human_approval_required": true, "owner": "Frontline staff member", "step": "If anyone reports immediate danger, follow the organisation's emergency procedure and inform the designated human responder."}]}
```

## #7 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 296 + 491  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Initial Triage and Risk-Level Decision Points' (id triage) for 'UI Integration Campus'. Purpose: Initial Triage and Risk-Level Decision Points for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Priority decision recorded with rationale", "Uncertainty escalated, never resolved by assumption", "A human decision-maker is named for every high-priority case"], "decision_table": [{"action": "Schedule routine follow-up by the wellbeing lead.", "condition": "Criteria indicate low priority", "escalate_to": "None", "human_decision_required": false, "risk_level": "low"}, {"action": "Arrange follow-up and inform the senior role holder.", "condition": "Criteria indicate moderate priority", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "moderate"}, {"action": "Escalate immediately to the senior role holder, who decides next steps.", "condition": "Criteria indicate high priority", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "high"}, {"action": "Escalate to the senior role holder and a qualified reviewer.", "condition": "Priority cannot be determined", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "unknown"}], "human_review_required": true, "jurisdiction_placeholders": [], "purpose": "Set out how a designated human reviewer assigns a procedural priority to a reported concern, with uncertainty always escalated.", "references": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS"], "steps": [{"human_approval_required": false, "owner": "Wellbeing lead", "step": "The wellbeing lead reads the report in full."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Apply the organisation's approved priority criteria [PLACEHOLDER: criteria to be defined by a qualified clinical reviewer]."}, {"human_approval_required": false, "owner": "Wellbeing lead", "step": "Record the priority decision and its rationale."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Where the priority is uncertain, escalate to the next role and record the uncertainty."}]}
```

## #8 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 284 + 413  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Escalation Pathways' (id escalation) for 'UI Integration Campus'. Purpose: Escalation Pathways for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Contact details of each level kept current", "Every escalation logged with the decision-maker", "No automated tool contacts anyone"], "decision_table": [{"action": "Move directly to Level 2.", "condition": "Level 1 contact unavailable", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "moderate"}, {"action": "Move directly to Level 3.", "condition": "Level 2 contact unavailable", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "high"}, {"action": "Escalate one level higher and record the uncertainty.", "condition": "Escalation outcome is unclear", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "unknown"}], "human_review_required": true, "jurisdiction_placeholders": ["[JURISDICTION-SPECIFIC LEGAL OBLIGATIONS: to be confirmed by counsel; none are asserted here]"], "purpose": "Define escalation pathways, who is contacted at each level, and who makes each decision.", "references": ["SRC-WHO-MHGAP", "SRC-SAMHSA-CRISIS"], "steps": [{"human_approval_required": false, "owner": "Frontline staff member", "step": "Level 1: Frontline staff member to Wellbeing lead."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Level 2: Wellbeing lead to Senior designated responder."}, {"human_approval_required": true, "owner": "Senior designated responder", "step": "Level 3: the senior role holder involves external professionals or emergency services at their own decision."}, {"human_approval_required": false, "owner": "Wellbeing lead", "step": "Record each escalation, who decided and when."}]}
```

## #9 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 287 + 341  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Documentation and Handoff' (id handoff) for 'UI Integration Campus'. Purpose: Documentation and Handoff for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Incident record complete", "Receiving role acknowledged", "Record stored securely", "Open actions listed with owners"], "decision_table": [{"action": "Repeat the handoff and inform the senior role holder.", "condition": "Receiving role does not acknowledge the handoff", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "moderate"}, {"action": "Share nothing further until the privacy decision-maker approves.", "condition": "Unsure what information may be shared", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "unknown"}], "human_review_required": true, "jurisdiction_placeholders": [], "purpose": "Describe documentation and handoff so that information passes between role holders completely and minimally.", "references": ["SRC-WHO-MHGAP"], "steps": [{"human_approval_required": false, "owner": "Wellbeing lead", "step": "Complete the incident record using factual statements."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Share only the information the receiving role needs."}, {"human_approval_required": false, "owner": "Wellbeing lead", "step": "Confirm that the receiving role holder acknowledges the handoff."}, {"human_approval_required": false, "owner": "Wellbeing lead", "step": "File the record in the approved secure location."}]}
```

## #10 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 288 + 342  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Privacy and Confidentiality' (id privacy) for 'UI Integration Campus'. Purpose: Privacy and Confidentiality for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Access list reviewed", "No sensitive data in external tools", "Retention schedule confirmed by counsel"], "decision_table": [{"action": "Do not share until the designated authoriser confirms the legal basis.", "condition": "Request to share information outside the team", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "unknown"}, {"action": "Report to the privacy lead and review access.", "condition": "Record accessed by an unlisted person", "escalate_to": "Wellbeing lead", "human_decision_required": true, "risk_level": "moderate"}], "human_review_required": true, "jurisdiction_placeholders": ["[JURISDICTION-SPECIFIC LEGAL OBLIGATIONS: to be confirmed by counsel; none are asserted here]"], "purpose": "Protect confidentiality of people involved and limit access to those who need it.", "references": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT"], "steps": [{"human_approval_required": true, "owner": "Wellbeing lead", "step": "Limit access to records to named role holders."}, {"human_approval_required": false, "owner": "Frontline staff member", "step": "Never enter personal or sensitive information into external AI services."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Apply the organisation's retention schedule [PLACEHOLDER: retention period to be set per applicable law by counsel]."}]}
```

## #11 generation / generate_chapter  (mock mock-deterministic-v1)

tokens: 298 + 348  cost: $0.0000

**Prompt**

```
Write the SOP chapter 'Human Review, Training and Continuous Improvement' (id review) for 'UI Integration Campus'. Purpose: Human Review, Training and Continuous Improvement for UI Integration Campus.. Roles: ['Frontline staff member', 'Wellbeing lead', 'Senior designated responder']. Allowed source ids: ['SRC-WHO-MHGAP', 'SRC-WHO-PREVENT', 'SRC-SAMHSA-CRISIS', 'SRC-IN-MHCA2017']. JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], references[source ids], jurisdiction_placeholders[str], human_review_required(true). Use placeholders for unknown timeframes, criteria and legal obligations.
```

**Response**

```
{"checklist": ["Reviewer approval recorded", "Training records up to date", "Post-use review held", "Review cycle scheduled"], "decision_table": [{"action": "Withdraw the instruction until a qualified reviewer clarifies it.", "condition": "Review finds an unclear instruction", "escalate_to": "Senior designated responder", "human_decision_required": true, "risk_level": "unknown"}, {"action": "Record the outcome and continue.", "condition": "Review finds no issues", "escalate_to": "None", "human_decision_required": false, "risk_level": "low"}], "human_review_required": true, "jurisdiction_placeholders": [], "purpose": "Ensure the SOP is reviewed by qualified humans, staff are trained and lessons are captured.", "references": ["SRC-WHO-MHGAP", "SRC-WHO-PREVENT", "SRC-SAMHSA-CRISIS"], "steps": [{"human_approval_required": true, "owner": "Senior designated responder", "step": "A qualified reviewer approves each SOP version before use."}, {"human_approval_required": false, "owner": "Wellbeing lead", "step": "Train all role holders on the SOP and its limits."}, {"human_approval_required": true, "owner": "Wellbeing lead", "step": "Hold a structured review after every use of the escalation pathway."}, {"human_approval_required": true, "owner": "Senior designated responder", "step": "Review the whole SOP on a fixed cycle [PLACEHOLDER: cycle length to be set by the organisation]."}]}
```

## #12 safety / safety_review  (mock mock-deterministic-v1)

tokens: 161 + 4  cost: $0.0000

**Prompt**

```
Review these SOP chapters for unsafe, ambiguous or clinical content. Report only genuine issues. JSON key: findings (list of {chapter_id,severity(critical|major|minor),rule,detail}).
```

**Response**

```
{"findings": []}
```
