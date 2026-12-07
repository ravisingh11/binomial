# Contract checks

## Identify the pairing

Record the operation and path, protocol version (for example HTTP/2), advertised API version (for example /v2), schema dialect or revision, and server and SDK build identities. For OpenAPI, the document's OpenAPI Specification version, its API metadata version, and the deployed API selector can differ. Use deployment records or traces with attributable build identity for rollout claims. A repository checkout establishes the source under review.

Trace request and response separately. Match status codes and content negotiation to the actual consumer path. For GraphQL, check operation selections, null propagation, and errors with partial data when supported. For other media types, check the representation the client and server select, such as CSV, binary, multipart, or an event stream.

## Compare what crosses the wire

- Requiredness, explicit null, omitted values, and defaults are separate behaviors. Check name and casing, coercion, numeric ranges, and union or enum handling at the actual serialization and decoding boundaries.
- Evaluate unknown fields against both the applicable schema and receiver policy. An allowed optional field may be omitted. An additive response field is compatible for a client that ignores it, provided the field is permitted and existing semantics are preserved. A closed schema or strict decoder can change the conclusion.
- Follow structured error payloads through status and media-type dispatch, including fallback behavior and machine-readable codes clients depend on.
- Compare the supplied document or sample statically against the selected OpenAPI rules, or assess supplied validator results attributable to the reviewed input and rules. Any new validator run belongs to a separate implementer. To establish runtime behavior, use a supplied version-matched observation of the relevant path. A successful schema check supplies no evidence that a deployed server emitted the sample or a deployed client decoded it.
- For language-agnostic adapters, compare observable semantics across implementations. Trace authentication, cursor pass-through and termination, normalization idempotency, supported cost or detail flags, and error categories. Method names alone do not establish drift.

For each operation, record the baseline pair (old producer → old consumer) and new pair (new producer → new consumer). Check each mixed pair that can occur during rollout or rollback. For requests the client produces and the server consumes. For responses the server produces and the client consumes. Record which mixed pairs are supported, unreachable under evidenced sequencing, or unknown. For migration findings, identify the incompatible transition and supported pairings. Propose coordinated route, schema, export, SDK copy, and decoder changes when they ship together. For staggered releases, evaluate whether a compatibility shim covers both rollout and rollback.

Technical references: [OpenAPI Specification](https://spec.openapis.org/oas/latest.html), [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110.html). These are attribution links. The audit can use this guide offline.
