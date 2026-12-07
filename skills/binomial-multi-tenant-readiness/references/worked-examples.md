# Worked examples · shared-host preview cache

All revisions, source excerpts, identities and records are fictional.

## Cache leak supported by source

**Scope.** Revision `preview-a`, preview reads and cache only. `preview/route.go:18–36` resolves a route slug and verifies server-side membership. Both tenants use one host and identity provider. The route slug is untrusted. The resolved tenant and verified membership establish the active scope. `preview/cache.go:20–32` indexes entries by tenant-local preview ID alone and returns a hit before the tenant-scoped database lookup. Other reads, writes, search, workers and operator controls are outside this review.

**Finding | high, confirmed static, high confidence.** After one tenant warms ID 42, a member of the other tenant can receive the first tenant's preview while requesting their own ID 42. The membership guard protects the route, while the cache lookup ignores the verified tenant. Key the cache by verified tenant and local ID and isolate or clear legacy entries. This blocks launch for the reviewed preview path.

**Shared fixture and verification record.** Ordinary Alice belongs only to tenant A and owns A/42 with value `sample-amber`. Ordinary Blake belongs only to B and owns B/42 with value `sample-blue`. Use a freshly reset synthetic store and cache for each row, with a test-only credential per identity. Environment alias `preview-fixture`, source `preview-a`. Method: warm the cache, issue the probe, and perform the listed follow-up own read for each cross-tenant case. No exact command supplied. Every row is proposed, outcome not run, runtime unverified. Evidence: source trace above. Missing: trusted enforcement and deployed-build identity. No fixture writes or requests occurred.

| Warm cache with | Probe identity and effective context | Probe target | Expected decision, returned data and effects |
| --- | --- | --- | --- |
| Alice reads A/42 | Alice in A | A/42 | 200, only `sample-amber`. May reuse A's entry. B unchanged. |
| Blake reads B/42 | Blake in B | B/42 | 200, only `sample-blue`. May reuse B's entry. A unchanged. |
| Blake reads B/42 | Alice in A, rejected if requesting B context | B/42 | Opaque denial, no B data or metadata, no cache update. A follow-up own read must return only `sample-amber` and preserve B's entry. |
| Alice reads A/42 | Blake in B, rejected if requesting A context | A/42 | Opaque denial, no A data or metadata, no cache update. A follow-up own read must return only `sample-blue` and preserve A's entry. |

The follow-up own reads while the other tenant's value is warm exercise the collision even when explicit foreign routes correctly deny access. Status and denial expectations are proposed for this fixture.

## Correct binding in source, service identity unknown

**Scope and evidence.** Fictional revision `preview-b` uses the same routes, identities and fixtures. `preview/route.go:18–36` verifies membership before access, and `preview/cache.go:20–32` uses the verified tenant and local ID for both lookup and fill. The caller-controlled slug cannot replace the verified tenant. No tenant isolation defect supported for this path. Confidence high for the inspected binding. No severity or repair assigned.

**Readiness and verification.** Preview boundary statically supported. Deployment readiness remains unverified. The trusted run record `report-b` establishes that the four fixture checks ran in `preview-fixture` against a staging origin. Deployment identity during the check window is unknown, so the result is unverified for `preview-b`. Rerun the same four fixture cases against a verified deployment of `preview-b`, with the expectations above. Exact command unavailable. The proposed rerun did not run in this review. Other boundaries remain outside scope.
