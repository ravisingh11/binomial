# Validation

API Contract Auditor, Dependency Remediation and Ruleset Governance received static review and synthetic behavior checks on December 7, 2026. This summary applies to those guides, not the entire collection.

- Independent static security review covered all 16 files in the three bundles and passed within that scope.
- The prior model evaluation passed **23 of 25 scenarios**: 12 of 12 independently authored scenarios and 11 of 13 supplementary scenarios.
- The guides remain static-review and proposal-only. No live APIs, dependency installations, package-manager commands or GitHub settings changes were exercised.

## Known limitations

Two Dependency Remediation answers were incomplete: one omitted the boundary between manifest-only authorization and a proposed lockfile handoff, as well as `npm ci` removing existing `node_modules`; another omitted an override expiry or removal condition. Reviewers also noted that missing sanitized registry mappings should be reported more explicitly.

These results are a small synthetic check, not proof of production safety, host enforcement or better real-world detection. The earlier model results are summarized here; raw responses and intermediate review history are not distributed with the skills.

## Useful checks

See [tests](tests/README.md) for the portable structural checker, its regression tests, and the 25 reusable review scenarios. Running the structural tests does not rerun or reproduce the prior model evaluation.
