# Worked examples · repository policy and history

All messages, diffs and policy evidence are fictional. This is read-only review.

## Custom type with a matching change

**Input and coverage.** Staged diff updates the authentication key rotation schedule in `auth/rotation.toml`. Message is `security(auth): schedule signing key rotation`. Text config enforces types `feat, fix, chore` and allows scope `auth`. The preset's inherited style requirements cannot be resolved from the supplied files.

**Expected review**

- **Grammar and spec validity** — valid Conventional Commit with a custom type. No breaking declaration.
- **Team policy and current enum** — fails the enforced type enum. Scope passes. Inherited style unknown.
- **Diff alignment** — aligned. The schedule is the only staged change.
- **Observed parser compatibility** — unverified for the configured parser and preset. No matching results supplied.
- **Compatibility recommendation** — if the team adopts `security`, add it to the enum and verify that the configured parser and preset versions recognize the custom header and each breaking form independently. No parser or config execution.
- **Suggested message** — `chore(auth): schedule signing key rotation`. The known type and scope rules allow it. Inherited style remains unknown.

## Root and merge with incomplete policy

**Input and coverage.** Requested history is all commits reachable from fictional merge `b222222`. Reviewed root `a111111` and merge `b222222`. Two branch commits are pending. Root adds the export command. Merge has two parents with different export behavior, and no parent or merge comparison policy was supplied. The requested current-policy audit uses `commitlint.config.cjs` at policy revision `c333333`. That config permits scope `cli` and inherits an unresolved type enum. The rules in force at the two reviewed commits are unavailable, so at-the-time compliance is unknown.

| Commit and message | Grammar | Team policy | Diff alignment | Parser evidence | Suggested message |
| --- | --- | --- | --- | --- | --- |
| `a111111` · `feat(cli): add export command` | Valid | Scope passes, type enum unknown, overall unknown | Aligned against the empty tree | Unverified | None needed for the observed change |
| `b222222` · `feat(cli)!: remove legacy export flag` | Valid, header declares the break | Scope passes, type enum unknown, overall unknown | Unknown pending a defined merge comparison | Unverified | Deferred pending comparison |

The absent breaking footer creates no grammar violation. The current index supplies no evidence about either historical change. No parser results or working tree changes.
