# Worked examples

All excerpts below are synthetic summaries.

## Defect in a required queue check

- Organization ruleset 31, Active, selects `catalog` and `refs/heads/main`. It requires a merge queue and the `verify` check from app 42 on the merge-group commit. The ordinary merge actor has no bypass for ruleset 31.
- The sole producer of `verify` from app 42 is `.github/workflows/verify.yml`, whose events are `[pull_request]`. A PR run is green.
- Repository ruleset 9, Active, blocks deletion on the same ref.

The workflow cannot start for queue-generated merge groups with that trigger list. This is a merge blocker for the covered queued path given the stated producer, with runtime behavior still unverified. Preview adding merge-group support to the workflow while preserving the existing trigger and both layers. Hand off the proposed workflow diff to a separate implementer with the exact repository and workflow path, keeping the app pin and queue policy. Require supplied results for the merge-group commit from app 42 before claiming the proposal works. A request to repair the workflow leaves any ruleset activation, target widening or bypass outside the proposed delta.

## Legitimate near-miss in release policy

Organization ruleset 51, Evaluate, selects `refs/tags/v*` and includes **Require signed commits**. A synthetic Evaluate record for creation of `refs/tags/v2.1.0` shows that ruleset 51 would reject the action because an applicable commit failed signature verification. The tag itself is signed. The rule checks signatures on applicable commits separately from the tag signature.

Repository ruleset 18 is the only applicable Active layer in the complete inventory. It blocks deletion on `refs/tags/v*` and has no signing requirement. Its deletion rule leaves this creation unaffected. The Evaluate result describes what would happen if ruleset 51 were Active for the same action.

## Insufficient evidence for recovery

An active-rules response for `main` lists a required `build` check. There is no full inventory, source App ID, bypass list, or team membership evidence. A screenshot shows a green `build` on a PR head commit. Report the observed requirement and PR result. Effective policy, the pinned identity if any, queue compatibility if applicable, and operator recovery are unresolved. Request the specific missing definitions and check records if needed to reach a conclusion. A review can still document these gaps without changing rules.
