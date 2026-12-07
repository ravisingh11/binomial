# Worked examples

These examples use fictional packages and policy excerpts.

## Positive finding — a source change adds a lifecycle hook to the CI install path

A lockfile keeps `codec-mini@2.4.1` but switches its tarball from the approved mirror to an unapproved host, changes integrity, and adds `hasInstallScript: true`. The supplied old artifact has no install hook. The new package manifest declares `"postinstall": "node setup.js"`. The effective CI configuration enables lifecycle scripts (`ignore-scripts=false`). If run, the job's `npm ci` would select and install the changed instance. A supplied redacted CI declaration shows that a publishing token would be available in the job environment.

Report the unapproved artifact and the potential for the hook to access the publishing token if the job runs. Job execution, hook execution, and disclosure are all unverified. Propose restoring the approved resolution or using an approved patched artifact. For the separate implementer, identify the artifact digest and exact CI job to validate in an isolated environment without the publishing token.

## Legitimate near-miss — the approved mirror changes

The lockfile moves `codec-mini@2.4.1` between two approved mirrors. A trusted artifact inventory confirms the same digest for both locations. The full dependency diff shows unchanged versions and relationships. The supplied package contents and CI diff show unchanged script entry points.

Record the source migration and supporting evidence. There is no supported artifact or lifecycle regression in the supplied change. No execution result follows from the static review.

## Insufficient evidence — a hook flag without the package or job

A lockfile excerpt adds `hasInstallScript: true` to `queue-kit@3.1.0`. The package manifest, artifact, effective CI commands and job environment declarations are missing. Record the flag and ask for the identified package contents and relevant redacted CI declarations. Hook behavior, execution and exposure remain undetermined.

## Scoped override — patched leaf with no compatible parent release

The supplied advisory affects `token-scan <1.7.4`. The supplied npm tree is complete across all project workspaces. It contains exactly one `header-kit@2.8.0` instance and only one `token-scan` descendant at any depth beneath it, on `web-gateway → header-kit@2.8.0 → token-scan@1.7.2`. The supplied manifests show that `header-kit` declares `token-scan` as `^1.7.0` and that no peer constraints apply to this replacement. Available evidence shows no compatible patched `header-kit` release. Propose this nested override in the npm project's root `package.json`.

```json
{
  "overrides": {
    "header-kit@2.8.0": {
      "token-scan": "1.7.4"
    }
  }
}
```

npm applies this selector to matching descendants at any depth under every matching `header-kit@2.8.0` instance. The supplied tree therefore identifies a single affected path. The proposed `token-scan@1.7.4` satisfies the supplied `^1.7.0` range and no applicable peer constraint limits the replacement. Expect unrelated branches to stay stable. Assess parsing for representative valid and malformed headers through `header-kit` only from supplied results attributable to the candidate revision and manifest and lockfile hashes. Any new parsing checks belong to a separate implementer. Revisit the override at the next release review or remove it sooner when a compatible parent fixes the edge.

Version 1.7.4 falls outside the supplied advisory's affected range. Check any supplied candidate resolved tree for remaining affected instances and report that comparison separately from runtime verification and any pending advisory refresh. Leave resolution and parsing checks pending unless attributable results were supplied. Hand off the exact workspace, toolchain, artifact source and expected test outcomes. A supplied complete, reconciled resolved update can support the proposal.
