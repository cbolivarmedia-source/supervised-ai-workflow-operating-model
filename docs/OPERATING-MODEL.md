# Supervised AI Workflow Operating Model v1.0

Status: authoritative. Normative words **must**, **must not**, **should**, and **may** indicate requirements, prohibitions, recommendations, and options.

## Purpose and principles

The model makes intent, evidence, permissions, quality, decisions, and ownership observable. Humans retain accountability. AI access is least-privilege; evidence is traceable; uncertainty is surfaced; validation is independent from implementation where practical; external, sensitive, destructive, irreversible, or public actions require explicit approval; completion claims follow evidence.

## Roles and responsibilities

- **Workflow Owner:** accountable for purpose, boundaries, risk, and final state.
- **Project Lead:** coordinates scope, artifacts, decisions, and handoffs.
- **AI-Assisted Builder:** drafts or implements only within the brief and records tool contribution.
- **Reviewer:** evaluates usability, grounding, and requirement fit.
- **Subject-Matter Expert:** resolves domain ambiguity and high-impact factual questions.
- **Technical Validator:** runs reproducible checks and records observed results.
- **Final Approver:** accepts, rejects, requests revision, rolls back, or stops.

One person may hold several roles, but each decision must name its accountable role. AI cannot hold an accountable role.

## Lifecycle

| Stage | Purpose | Inputs | Required activities | Outputs | Human / permitted AI role | Approval | Stop conditions | Exit and handoff |
|---|---|---|---|---|---|---|---|---|
| 1 Discover | Understand current work | request, stakeholders, observable evidence | interview, inspect, separate facts from inference | discovery record, source candidates | Owner directs; AI summarizes read-only evidence | owner confirms understanding | sensitive access or unverifiable premise | confirmed evidence to Define |
| 2 Define | State the problem and outcome | discovery record | write problem, users, constraints, non-goals | problem statement | Lead decides; AI drafts | owner accepts problem | solution prescribed without evidence | accepted problem to Prioritize |
| 3 Prioritize | Select valuable bounded work | candidate problems | score impact, feasibility, urgency, risk | ranked backlog | Owner chooses; AI calculates/explains | owner selects item | no decision basis | selected item to Scope |
| 4 Scope | Bound work, risk, sources, permissions | selected item | classify risk/data, list deliverables, allowed/prohibited actions, rollback needs | scope, risk, source inventory | Owner owns boundaries; AI identifies gaps | approver authorizes scope | red action lacks authority; secrets or real sensitive data unnecessary | approved controls to Brief |
| 5 Brief | Make execution unambiguous | approved controls | define tasks, acceptance, checkpoints, reporting and escalation | execution brief, acceptance criteria | Lead authors; AI checks completeness | lead releases brief | ambiguous owner, approval, or success test | executable brief to Build |
| 6 Build / Execute | Produce bounded work | released brief, approved sources | implement in reversible increments; log deviations and contributions | draft artifacts, status reports | Builder acts within permission | checkpoint approval when required | scope drift, hidden action, unexpected sensitive data, destructive uncertainty, failed hard gate | candidate output to Evaluate |
| 7 Evaluate | Judge AI/output quality | candidate, sources, acceptance | score rubric; identify unsupported claims, omissions, safety defects | evaluation record, defects | Reviewer evaluates; AI may assist comparisons | reviewer accepts or returns | automatic-fail condition | accepted candidate to Validate or revision to Build |
| 8 Validate | Test technical behavior | accepted candidate, validation plan | run reproducible tests; inspect warnings, links, safety and rollback | validation report | Validator observes; AI may execute approved tests | validator signs result | required test failure or unverifiable result | passing evidence to Human Review |
| 9 Human Review | Make accountable decision | output, evaluation, validation, risks | inspect evidence; approve, revise, reject, rollback, or stop | approval-gate record | Final Approver decides; AI cannot approve | explicit recorded decision | ambiguous approval, new risk, unresolved severe defect | approved artifact to Handoff; otherwise routed decision |
| 10 Handoff | Transfer usable ownership | approved artifact and evidence | inventory files, instructions, limitations, support and rollback | handoff package | Lead enables recipient; AI drafts | recipient acknowledges | missing owner or unusable instructions | accepted handoff to Close |
| 11 Close | Verify work is actually complete | handoff, approvals, Git/artifact state | reconcile scope, limitations, risks, publication/deployment state, lessons | closeout report | Owner classifies; AI assembles evidence | owner closes | stopped work mislabeled complete; open blocker contradicts status | honest final state to Reuse |
| 12 Reuse | Preserve validated patterns | closeout and lessons | generalize only supported patterns; propose controlled model change | reusable lesson or change request | Owner approves generalization; AI synthesizes | model owner approves change | inference presented as proven practice | governed update or archived learning |

## State distinctions

A draft is unapproved. Implementation is produced work, not proof. Evaluation assesses quality; validation tests behavior. Local test success is not production readiness. Human approval cannot be inferred from silence. Project closeout does not authorize deployment or publication; publication requires a separate public-safety and owner decision.

## Discovery, prioritization, scope, and evidence

Evidence entries record source, date, type, relevance, access boundary, public-safety status, confidence, and fact/inference status. Use only approved sources. Prefer primary evidence and minimum necessary access. Never treat a filename, self-declared completion label, or AI assertion as proof. Prioritization uses recorded impact, feasibility, urgency, risk, dependency, and confidence; the owner chooses rather than blindly following a score.

The scope must name objectives, deliverables, exclusions, data classes, systems, allowed actions, prohibited actions, checkpoints, approval owners, stop conditions, and rollback. New information that changes these requires change control.

## Risk and autonomy classification

Risk depends on context, data, reversibility, destination, and consequence—not the tool name.

| Level | AI may do | Human approval required | Prohibited without new authority | Evidence and audit | Mandatory stops |
|---|---|---|---|---|---|
| **Green / low** | local drafting, synthetic data, read-only analysis, docs, local tests, reversible sandbox edits | scope release and final acceptance | external send/publish, secrets, real sensitive data | brief, source list, validation, attribution | unexpected external access, sensitive data, scope drift |
| **Yellow / controlled** | specifically approved package/environment change, limited write, browser automation, external API or staging action | before action and at checkpoints; exact target and rollback | broader writes, production, unrelated accounts/data | action log, snapshot, validation, approval records | target mismatch, cost/permission ambiguity, rollback failure, new risk |
| **Red / high** | analysis or preparation only unless an authorized policy expressly permits more | accountable human before every consequential action | unsanctioned customer/employee data handling, sending, publishing, production deployment, secrets, purchase, destructive or irreversible work, legal/HR/credit/payment/financial decisions | decision record, least privilege, audit trail, independent review, recovery plan | missing authority, ambiguous recipient, irreversible uncertainty, safety/privacy breach |

## Allowed and prohibited actions

The execution brief must use an allowlist. Silence is not permission. AI must not conceal external actions, bypass approvals, fabricate results, expose confidential data, claim completion without evidence, or expand scope merely because a tool is available. When a stop condition fires, preserve state, record evidence, contain risk, notify the owner, and wait for a decision.

## Evaluation and technical validation

Use the [Evaluation Rubric](EVALUATION-RUBRIC.md). Revision is allowed for bounded correctable defects when sources and scope remain valid. Escalate unclear authority, repeated major defects, new high-risk context, or evidence conflict. Stop for any automatic failure. Validation must name environment, commands/checks, expected and observed results, failures, warnings, evidence, and validator. A validator should not rely solely on the builder's self-report.

## Change control

A change request records trigger, current baseline, proposed difference, rationale, affected requirements and risks, alternatives, rollback, validator, and approver. Work pauses when the change exceeds approved scope. Accepted operating-model changes update `VERSION`, this source of truth, affected templates/examples/tests, and `CHANGELOG.md`.

## Rollback and recovery

Before material change, record starting state, snapshot or commit, intended change, known risks, stops, restoration steps, post-rollback verification, responsible approver, and possible residue. A recovery record captures defect, severity, affected scope, containment, correction, retest, and completion decision. Rollback success must be verified; attempting restoration is not proof.

## Handoff, closure, and reuse

Handoff names owner, artifact inventory, operating steps, approvals, known limits, risks, support boundary, rollback, and next action. Closeout reconciles completed and incomplete scope, validation, approval, Git/artifact state, deployment/publication state, lessons, reusable patterns, and classification. “Work stopped” is not “project completed.” Reuse preserves a pattern only when evidence shows it worked; otherwise label it a hypothesis.

## Contribution attribution

Record Christian's verified discovery, decisions, scope, review, revisions, diagnoses, approvals, and outcome validation separately from AI drafting, implementation, analysis, and test execution. Record independent verification and unresolved inference. Resume or case-study claims must match evidence; do not imply manual authorship of AI-assisted implementation.

## Public presentation boundaries

Public artifacts exclude private paths, credentials, private infrastructure, personal/customer/employee records, confidential material, and unsupported metrics. Public presentation is a separate approval gate. See [Public Claims](PUBLIC-CLAIMS.md).
