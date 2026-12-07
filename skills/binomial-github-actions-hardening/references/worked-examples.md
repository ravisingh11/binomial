# Worked examples · privileged workflow inputs

All repository files, revisions, settings and evidence below are fictional. These reviews use static evidence.

## Privileged job consumes an untrusted script

**Coverage.** Fictional revision `workflow-a` and its proposed diff in `.github/workflows/triage.yml`. Direct workflow with no reusable caller. The review includes the checkout, local script invocation and both sibling API operations.

**High | confirmed source crossing.** The `pull_request_target` event at line 3 has a trusted base workflow definition. A fork-controlled head ref supplies checkout files at lines 15–17. The triage job invokes a local script from that checkout at line 20 with a test deployment credential in its environment. That consumer runs with access to the credential, exposing deployment authority to the fork-controlled file. The later API steps do not need that script. Run untrusted work in a credential-free context and keep trusted label and status operations in a separate job using trusted code and validated data.

**Permission rationale.** At this revision, the triage job declares `contents: write`, `issues: write`, and `statuses: write` at lines 8–12. Checkout needs `contents: read`. The issue-label operation at line 25 requires `issues: write`, and the sibling commit-status operation at line 28 requires `statuses: write`, per the supplied operation contracts. The trusted job needs all three corresponding grants if it retains checkout and both operations. The script has no justified grant. Effective grants are unknown because deployed settings were not supplied. The deployment credential is separate from the repository token.

**Verification gaps.** Platform version, effective environment restrictions, and whether the status is a required check remain unverified. Syntax unverified. No workflow run or edits.

## Checkout signal with unresolved consumer

**Coverage.** Fictional revision `workflow-b`, diff in `.github/workflows/reusable-label.yml`. Inspected visible callee and supplied caller excerpt. The caller dispatches from `pull_request_target`; its full policy and effective grant are missing.

**Disposition | no confirmed privileged crossing.** The callee checks out a fork head at line 14 with its persisted credentials disabled. A visible trusted label step at line 21 receives the PR number as data and never reads checkout files. An opaque remote step at line 19 has an unreviewed consumer contract. There is no independent evidence of exposure at checkout. Confirm whether the remote step reads or executes workspace files before assigning a finding or severity. Remove unused checkout if the operation inventory confirms it is unnecessary.

**Permission rationale.** The callee declares `contents: read` for checkout and `issues: write` for the visible label operation. Its effective grants are unknown. The opaque step's grant requirements are unknown. A replacement permissions block is provisional until the caller and all affected operations are accounted for.

**Verification gaps.** Caller revision and settings, pinned action content, platform version, required-check and environment dependencies, and syntax remain unverified. No workflow run or edits.
