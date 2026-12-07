# Binomial Skills

Focused skills from [Binomial](https://binomial.network) for software review, quality, documentation and release preparation.

## Skills

| Skill | Purpose |
| --- | --- |
| [binomial-api-contract-auditor](skills/binomial-api-contract-auditor/SKILL.md) | Review API contracts and producer–consumer compatibility. |
| [binomial-app-store-launch-studio](skills/binomial-app-store-launch-studio/SKILL.md) | Prepare launch copy, media plans and store materials from local assets. |
| [binomial-app-store-readiness-review](skills/binomial-app-store-readiness-review/SKILL.md) | Review app source, release artifacts and store evidence. |
| [binomial-bug-hunter](skills/binomial-bug-hunter/SKILL.md) | Find bugs, challenge findings and propose focused fixes. |
| [binomial-code-review](skills/binomial-code-review/SKILL.md) | Review changes for defects, regressions and compatibility issues. |
| [binomial-commit-message-enforcer](skills/binomial-commit-message-enforcer/SKILL.md) | Check commit messages against conventions and their changes. |
| [binomial-config-drift-auditor](skills/binomial-config-drift-auditor/SKILL.md) | Compare configuration values, precedence and environment differences. |
| [binomial-data-model-migration-review](skills/binomial-data-model-migration-review/SKILL.md) | Review schema changes, migrations, backfills and rollback plans. |
| [binomial-dependency-remediation](skills/binomial-dependency-remediation/SKILL.md) | Plan focused dependency updates and verification. |
| [binomial-dependency-risk-review](skills/binomial-dependency-risk-review/SKILL.md) | Assess dependency changes, compatibility and maintenance risks. |
| [binomial-docs-sync](skills/binomial-docs-sync/SKILL.md) | Bring documentation into line with implementation. |
| [binomial-frontend-regression-review](skills/binomial-frontend-regression-review/SKILL.md) | Review UI changes for layout, interaction and accessibility regressions. |
| [binomial-full-product-review](skills/binomial-full-product-review/SKILL.md) | Review a product across behavior, architecture and delivery. |
| [binomial-github-actions-hardening](skills/binomial-github-actions-hardening/SKILL.md) | Review workflow permissions, inputs and execution boundaries. |
| [binomial-ios-release-qa](skills/binomial-ios-release-qa/SKILL.md) | Review iOS release test coverage and candidate evidence. |
| [binomial-ios-testflight-release-cycle](skills/binomial-ios-testflight-release-cycle/SKILL.md) | Organize candidate, testing and distribution evidence from local exports. |
| [binomial-license-compliance](skills/binomial-license-compliance/SKILL.md) | Review supplied dependency licenses and distribution requirements. |
| [binomial-linked-app-architecture-review](skills/binomial-linked-app-architecture-review/SKILL.md) | Review contracts and boundaries between connected app components. |
| [binomial-linked-app-diagnose](skills/binomial-linked-app-diagnose/SKILL.md) | Trace integration failures through local source and logs. |
| [binomial-linked-app-handoff](skills/binomial-linked-app-handoff/SKILL.md) | Prepare an implementation handoff with contracts and acceptance criteria. |
| [binomial-linked-app-implementation-slice](skills/binomial-linked-app-implementation-slice/SKILL.md) | Define focused changes across connected app components. |
| [binomial-linked-app-tdd](skills/binomial-linked-app-tdd/SKILL.md) | Design regression-first changes for connected app behavior. |
| [binomial-multi-tenant-readiness](skills/binomial-multi-tenant-readiness/SKILL.md) | Review tenant isolation and cross-account access boundaries. |
| [binomial-observability-gap-review](skills/binomial-observability-gap-review/SKILL.md) | Identify gaps in logs, metrics, traces and failure diagnosis. |
| [binomial-onboarding-doc-builder](skills/binomial-onboarding-doc-builder/SKILL.md) | Create practical project onboarding documentation. |
| [binomial-refactor-safety-check](skills/binomial-refactor-safety-check/SKILL.md) | Review refactoring scope, behavior preservation and verification. |
| [binomial-release-readiness](skills/binomial-release-readiness/SKILL.md) | Assess release evidence, dependencies and rollback plans. |
| [binomial-repo-admin-hygiene](skills/binomial-repo-admin-hygiene/SKILL.md) | Review repository administration from supplied settings exports. |
| [binomial-repo-bootstrap](skills/binomial-repo-bootstrap/SKILL.md) | Plan a consistent project structure and local development setup. |
| [binomial-ruleset-governance](skills/binomial-ruleset-governance/SKILL.md) | Review repository rules and change-control configuration. |
| [binomial-security-audit-lite](skills/binomial-security-audit-lite/SKILL.md) | Perform a focused source review for security issues. |
| [binomial-spec-driven-development](skills/binomial-spec-driven-development/SKILL.md) | Turn requirements into specifications, plans and acceptance tests. |
| [binomial-test-gap-finder](skills/binomial-test-gap-finder/SKILL.md) | Identify missing tests and propose decisive regression cases. |
| [binomial-testflight-feedback-triage](skills/binomial-testflight-feedback-triage/SKILL.md) | Group and prioritize feedback from local tester exports. |

## Focused review guides

The following skills provide standalone references and worked examples for reviewing supplied evidence:

| Skill | Use it when | Expected output |
| --- | --- | --- |
| [API Contract Auditor](skills/binomial-api-contract-auditor/SKILL.md) | An API or client change may affect compatibility across deployment versions | Producer–consumer comparison, affected rollout combinations, proposed fixture checks and explicit evidence gaps |
| [Dependency Remediation](skills/binomial-dependency-remediation/SKILL.md) | A dependency needs a scoped upgrade or vulnerability repair | Dependency-path assessment, lifecycle and override risks, proposed verification and rollback plan |
| [Ruleset Governance](skills/binomial-ruleset-governance/SKILL.md) | Branch or tag protections need review | Effective-policy assessment, before/after proposal, bypass considerations and verification requirements |

Worked examples: [API compatibility](skills/binomial-api-contract-auditor/references/worked-examples.md) · [Dependency review](skills/binomial-dependency-remediation/references/worked-examples.md) · [Repository protections](skills/binomial-ruleset-governance/references/worked-examples.md). These use fictional evidence and distinguish supported findings from missing information.

These guides preserve their review-only scope. They analyze supplied local evidence and propose changes; they do not install dependencies, execute candidate code, probe live APIs or apply GitHub settings. A proposal is not proof that a repair or protection is effective.

See [validation](VALIDATION.md) for the review summary and known limitations, and [tests](tests/README.md) for package checks and review scenarios. The recorded model evaluation covers these named skills, not every package in this repository.

## Installation

Download this repository or clone it:

```sh
git clone https://github.com/ravisingh11/binomial.git
```

Copy the complete folder for each skill you want into your assistant's skill directory. Keep its bundled references, scripts and license together. Select the skill by name and provide the local files or task context it needs.

## License

Copyright (c) 2026 Binomial. Released under the [MIT License](LICENSE). [Source credits](SOURCE_NOTICES.md).
