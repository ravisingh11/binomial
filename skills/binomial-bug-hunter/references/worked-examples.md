# Worked examples · export finalization

All files, revisions, job records, and observations below are fictional. The commands are illustrative records.

## Duplicate completion notice

**Scope and input.** Findings only. Clean revision `1111111111111111111111111111111111111111`, supported single-worker mode. Inspected `export/finish.go:18–41`, `export/worker.go:60–89`, and `export/finish_test.go:10–45`. Pending source: none for this mode. Excluded: distributed workers and mail transport. Static status: static-reviewed.

**Finding | medium, high confidence, duplicate enqueue confirmed in a run.** A successful export followed by a repeat of the same completion callback should create one notice, per the existing test contract. The worker permits callback replay after an acknowledgment timeout (`worker.go:74`). The finalizer skips a duplicate completion update but still queues a notice (`finish.go:28–37`). The run queued two notice records for one export. Duplicate delivery is a potential downstream impact, with mail transport outside the scope of the run. Both callbacks follow the same finalizer path. A failed export exits before enqueueing.

**Challenge | self-review pending independent review.** The discovering reviewer checked whether the completion guard returns early or whether the queue deduplicates. The guard skips only the update. The queue accepts both records with distinct IDs. The controlled replay establishes the failure under these conditions. Frequency remains unknown.

**Decisive check and verification.** Replay a completion twice in one worker using an in-memory notice queue and expect one notice. Suggested repair: enqueue only on the successful transition. Repair and post-fix verification: not requested, no edits, not run.

**Illustrative runner record**

- Pre-dispatch: existing request authorizes this replay only. Authenticated runner policy record `isolation-31` identifies disposable guest `trial-31`, job `export-replay`, image `fixture-image-v1`, Go `1.24.0`, and independently verified denial of ingress, egress, DNS and host services. Effective mounts expose only a read-only approved input volume, with disposable guest scratch and no host mounts, sockets, devices or credentials.
- Input binding: trusted provisioning and independent guest inventory agree on the full revision above, a clean tree, and a zero-byte dirty artifact. Format for this clean case is an empty byte stream. SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Fixture file is exactly the three bytes `abc`, the synthetic export ID. Its SHA-256 is `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`. Replay harness is tracked at the pinned revision and uses no separate harness inputs.
- Approved invocation: argv `["go","test","./export","-run","^TestReplayNotice$"]`, cwd `/review/source`.
- Post-run: authenticated job record `run-31` links to the approved job and matches the command, cwd, input binding, and enforced policy above. Exit status 1. Trusted log artifact `run-31/test-output` contains the redacted assertion “notices: got 2, want 1.” The assertion and source trace support the specific runtime finding.

## Rejected duplicate claim

**Scope and input.** Clean revision `2222222222222222222222222222222222222222`, single-worker replay only. Inspected the three source files above at that revision. Static-reviewed, no pending source for that flow. Other worker modes and transport excluded.

**Candidate | disproved, high confidence, severity unassigned.** Same supported replay trigger and one-notice contract. The revised finalizer returns before enqueue on a repeated completion (`finish.go:28–39`), and the worker still routes both callbacks through it (`worker.go:74`). Skeptical self-review checked the timeout and success paths for a bypass and found neither can enqueue again. Challenge status: self-review pending independent review. No supported duplicate-notice impact and no repair proposed.

**Verification.** The supplied `run-31` covers the earlier revision. Runtime-unverified for this snapshot. The same replay check is proposed and not run. No edits or post-fix verification.
