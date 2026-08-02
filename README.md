# Supervised AI Workflow Operating Model

**Version 1.0.0 · COMPLETE — INTERNAL OPERATING MODEL · Human approval required**

This is a documentation-first framework for directing AI-assisted projects through structured discovery, scoped execution, verification, review, handoff, and closure. [The Operating Model](docs/OPERATING-MODEL.md) is the primary source of truth. Supporting documents explain completion, public claims, and evidence. Templates are reusable forms; the example is fictional and complete.

## Start a project

1. Copy the applicable files from [`templates/`](templates/README.md), beginning with intake, discovery, scope, risk, sources, execution brief, and acceptance criteria.
2. Name a Workflow Owner and Final Approver, classify risk from context and data, and record prohibited actions.
3. Follow the lifecycle and do not cross an approval gate without recorded human approval.
4. Run `python3 scripts/validate_operating_model.py` before closeout.

Completion requires accepted outputs, passed technical validation, recorded human approval, a usable handoff, honest limitations, and a closeout record. Deployment and public publication are separate decisions.

## Package map

- [`docs/OPERATING-MODEL.md`](docs/OPERATING-MODEL.md): normative v1.0 model
- [`docs/COMPLETION-SPEC.md`](docs/COMPLETION-SPEC.md): release acceptance criteria
- [`docs/EVALUATION-RUBRIC.md`](docs/EVALUATION-RUBRIC.md): project-level output scoring
- [`docs/PUBLIC-CLAIMS.md`](docs/PUBLIC-CLAIMS.md): public presentation boundaries
- [`templates/`](templates/README.md): 21 reusable templates
- [`examples/synthetic-operations-report/`](examples/synthetic-operations-report/README.md): complete fictional example
- [`assets/`](assets/lifecycle.svg): three public-safe diagrams
- [`preview/`](preview/index.html): dependency-free local evidence preview
- [`evidence/PUBLIC-SAFE-EVIDENCE-MANIFEST.md`](evidence/PUBLIC-SAFE-EVIDENCE-MANIFEST.md): future case-study source of truth

## Governance

Changes require a change request, impact review, owner approval, version update, changelog entry, and passing validation. Major changes alter lifecycle or control semantics; minor changes add compatible guidance; patches clarify without changing requirements.

This package is not an autonomous platform, production orchestration service, compliance guarantee, enterprise-deployment claim, measured-impact proof, or evidence that every historical project followed v1.0 exactly.
