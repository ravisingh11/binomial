# Synthetic tenant isolation matrix

## Dispatch and evidence requirements

Verify these prerequisites before commissioning setup, fixture operations, or runtime checks. Keep candidate code and live requests off the reviewer host. If any prerequisite is missing or cannot be verified, continue statically and label any proposed new run as not run.

- Obtain explicit user authorization for the nonproduction environment, the check scope, and any fixture writes, impersonation, or cleanup. Scope external writes separately.
- Confirm the exact allowed origins for all API, UI, and auth targets by scheme, host, and port. Require the runner to enforce egress restrictions to the approved endpoints and block out-of-scope redirects before any follow-up request.
- Verify effective isolation through the trusted runner control plane or a trusted operator with platform enforcement evidence. Require a separately controlled disposable runner with only approved inputs and disposable writable state. Exclude host credentials, workspace mounts, control sockets, and access to host services and metadata endpoints. Bind the reviewed revision and exact dirty change artifact to the runner's materialized source before execution.
- Use dedicated synthetic tenants, test-only identities and credentials, and isolated, resettable test stores, cache and queue. Keep production origins, data, cookies, credentials and real impersonation outside the run.
- For an external test service, verify deployment identity through a trusted deployment record that maps the allowed origin to the build or artifact serving the reviewed source. Confirm that identity covers the check window. Runner source binding alone establishes only the runner's inputs.

For supplied or completed runs, match these prerequisites to the trusted record for the actual run ID, source and change digest where applicable, deployment identity, environment and fixtures, target origins, and effective enforcement. Record execution as observed when trusted evidence establishes that the check ran. If a prerequisite such as deployment binding is unverified, preserve the observed execution and mark the result unverified for the reviewed revision.

## Fixtures and case design

State the synthetic assignments once in the report. Use the supplied fixture IDs or propose concrete IDs, for example tenant A with ordinary user Alice A and resource A1, and tenant B with ordinary user Blake B and resource B1. Alice A belongs exclusively to A and Blake B exclusively to B. Assign both resources the same tenant-local ID where supported (for example, 42) and distinct synthetic values so a cache mix-up is visible. Add a test-only operator identity for the approved impersonation control when supported. Use test-only credentials and resettable test storage, cache and queue. Never copy production records, cookies, or identities.

For each applicable boundary, name the request or operation, acting identity, effective tenant context, and target. Cover Alice A acting on A and Blake B acting on B as positive controls, plus Alice A targeting B and Blake B targeting A as separate cross-tenant cases. For each case state the expected response status or decision (including worker outcomes), returned or withheld data, and allowed or forbidden side effects. Use the service contract where known and label assumptions as proposed expectations. Record why any boundary is inapplicable.

| Surface | Positive control | Expected cross-tenant denial |
| --- | --- | --- |
| Read | Own resource is returned | Denied or opaque absence without foreign fields or metadata |
| Write | Own resource can be changed | Denied and foreign state unchanged |
| List/search | Own results, including pagination, are visible | No foreign records, counts, or cursor data |
| Cache | Own cached value can be reused | A foreign cache entry is never served or overwritten, including after warming the cache |
| Background jobs | Own scoped job has its expected effect | Mismatched tenant/resource job is rejected or safely ignored without foreign effects |
| Impersonation | Designated test operator gets scoped, expiring access and an audit event | Ordinary users are denied, and expired or wrong-tenant operator context cannot act |

Apply the same case format to host/token mismatch and suspension where applicable. Mark a planned case as proposed and its execution as not run when no run occurred. If execution cannot be established, mark the outcome unverified. Record observed outcomes and evidence provenance only for supported observations.
