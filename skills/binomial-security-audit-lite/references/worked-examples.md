# Worked examples · authentication diagnostics

All revisions, paths, evidence and values below are fictional. The audit covers one authentication failure path. Deployment bindings, retention and other sinks were outside supplied source.

## Sensitive field reaches a sink

**Scope and evidence.** Revision `diagnostic-a`, clean working state. `auth/deny.go:38` sends an authorization field to the failure logger. `diag/logger.go:22–40` formats the full object and writes it to the configured sink. Evidence description: the formatted authorization field contains `[TOKEN]`.

**Finding | high, confirmed static failure, high confidence.** The formatter can expose a reusable credential to readers of the log. Actual deployment reachability, retention and reader access are needs-context with unassigned severity. Repair: allowlist reason code and correlation ID before formatting and preserve those diagnostics.

**Verification.** In a separately authorized test-only setting, exercise the failure formatter and sink with a synthetic sensitive field and an in-memory sink. Expect the reason code and correlation ID in the captured output and the synthetic sensitive field and value absent. Execution status: not run. No supplied runtime result or artifact. Remaining exposure: deployed logger binding, retention and access are unverified. No edits.

## Effective pre-sink allowlist

**Scope and evidence.** Revision `diagnostic-b`, clean working state. `auth/deny.go:38` still hands an object containing an authorization field to the logger. The named logger binding at `app/wiring.go:16` routes it through `diag/logger.go:22–40`, which projects only reason code and correlation ID before formatting. Both sinks on this path receive only the formatted projection. An unrelated deployment sink binding is unavailable.

**Disposition | leak claim rejected for the inspected path, high confidence.** The inspected path withholds `[TOKEN]` from both sinks. Unassigned severity for the needs-context question of whether the uninspected deployment binding can receive raw failure events. No leak or repair supported for the reviewed path.

**Verification.** Have the deployment owner check the effective logger bindings for the reviewed build using the redacted call trace above. Expect every binding that receives these failure events to receive only the projected fields, or evidence that the unrelated sink cannot receive these events. Execution status: not run. No deployment artifact or runtime result supplied. Remaining exposure: uninspected deployment wiring and sinks. No edits.
