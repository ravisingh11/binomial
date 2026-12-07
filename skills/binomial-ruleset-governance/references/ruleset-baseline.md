# Local protection review checklist

This checklist expresses review criteria, not a complete or current provider API schema. Evaluate only fields and behavior supported by the supplied policy exports and workflow definitions.

Build an inventory by repository or organization owner, rule ID, target type, state, repository selection, include and exclude conditions, rule parameters, bypass actor type and ID, mode and source. Resolve default-branch selectors from supplied repository metadata and match exact refs. Where push rules are relevant, check repository and fork-network scope.

For a branch, select one effective classic protection. A rule naming the specific branch takes precedence over wildcard rules. Among matching rules of the same precedence, older rules take priority. Record candidate patterns and ordering evidence and keep the result conditional if the winner cannot be established. An active-rules response alone may omit relevant definitions or inherited policy.

Combine the effective classic rule, where present, with all applicable Active rulesets for the exact ref, action and actor. Evaluate can record would-be outcomes and leaves enforcement unchanged. Disabled definitions are inventory only. Check direct updates, PR merges, force pushes, deletions and tag actions independently. Determine bypass separately for each enforcing layer. A PR-only bypass does not cover a direct push.

- Identify protected branches and tags, including wildcard matches and exceptions.
- Check whether force updates or deletions can bypass intended protections.
- Match required checks to both their names and producing application identities.
- Confirm that each applicable change and queue event can produce its required checks. For GitHub Actions, check `merge_group` coverage for required checks on the queued commit. For external CI, inspect supplied evidence of queue integration. Compare exact context, pinned App ID, triggers, filters, job naming and commit identity. A green PR-head check leaves the queued commit unverified. Review failures and runner capacity before proposing a new requirement.
- Preserve review requirements, existing protections and inherited constraints.
- Identify every bypass principal and the exact mode in which it can act.
- Review signed-commit or linear-history requirements against supplied contributor workflow evidence.
- Check release/tag restrictions only when those release paths exist.
- Distinguish inactive, evaluation-only and enforced rules from exported evidence.
- Propose recovery with the operator, exact ref and action, authority on every blocking layer, and who can restore the captured prior fields. Mark untested recovery and unknown permissions explicitly.

Record unknown provider capabilities explicitly; this package neither retrieves remote rules nor applies them.

Technical references credited to GitHub Docs. These links are attribution. The reference above can be used offline.

- [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
- [About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
