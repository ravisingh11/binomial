# Redacted findings and verification

Record severity, status, relative path and line or approved evidence ID, broken control, consequence, and smallest repair. Report a confirmed static control failure as such. Where runtime configuration determines exposure, use needs-context for the exposure claim.

Use critical for broad compromise or severe loss, high for credible sensitive access or privilege compromise, medium for a bounded weakness, and low for limited impact. Record evidence confidence separately. For an unresolved question, use unassigned severity or give a conditional severity with the prerequisite that determines reachability or impact.

Prefer a relative location and a description to raw snippets. If a snippet is necessary, replace credentials, tokens, personal data, and internal endpoints with typed placeholders. Remove encoded, derived, and partially masked values that would still identify or expose the original. Apply the same rule to attachments, commands, logs, and filenames.

> High, confirmed static failure. `src/webhook.ts:42` emits an authorization header in failure logs. Redacted example: `Authorization=[TOKEN] apiKey=[CREDENTIAL] recipient=[PII] upstream=[INTERNAL_ENDPOINT]`. Log readers could obtain reusable credentials if this path runs with live traffic. Remove sensitive fields and emit a reason code and request correlation ID.

For a supplied runtime result, record producer and artifact ID, exact source state, check scope, environment and applicable controls, observed result, and residual exposure.

Record revision, verification method, check or sanitized command, outcome (passed, failed, partial, or not run), redacted evidence, and residual risk. A static repair review can establish removal of a code path and still leave deployment or log retention unverified. Keep evidence gaps visible and close findings only within the scope actually verified.

For the logging finding above, propose a separately authorized test of the repaired formatter using synthetic sensitive fields and an in-memory log sink. Expect the reason code and correlation ID to appear and all synthetic sensitive values to be absent. Execution status — not run.
