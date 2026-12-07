# Worked examples

## Fixture repair with an excluded manifest

A separate implementer’s proposed output scope permits edits to `exports/items.json` and `sdk/fixtures/events.json`. The proposed change to the authoritative `exports/items.json` would invalidate its digest in `exports/manifest.json` and require updating `sdk/fixtures/items.json`. Both required outputs are excluded. Leave the items export, manifest, and items copy untouched and report both excluded paths. The events export independently matches its existing manifest entry, and the events SDK copy has drifted. Propose that the separate implementer restore only the events copy from that export and check its digest against the existing manifest. Return the two missing output paths for the separate implementation handoff.

## Positive defect in response decoding

In this fictional example, supplied release metadata pairs server s18 with SDK c7 for GET /v2/items. The handler's 200 JSON branch passes through the serializer field `item_id: str` unchanged. The supplied c7 source shows that the success decoder requires `itemId` as a string, declares no alias, and receives the response keys without global key conversion or preprocessing. The /v2 schema requires `itemId`. Every success on that branch fails c7 decoding under the stated pairing. Report one static response finding covering both the schema disagreement and client impact. Propose restoring the documented wire name. Assess any supplied decoder results attributable to the relevant revisions, exported fixture digest and runner. In this example, deployment and execution remain unverified. Hand off any new run of c7’s production decoder on the corrected success fixture to a separate implementer.

## Near miss with an optional response field

The /v3 CSV contract defines required `id` and optional `label` columns and permits extra columns. The supported client reads columns by header name, requires only `id`, and ignores other headers. Two producer branches emit `id` alone and `id,region`, respectively. Both are compatible with the stated contract and client. Neither a missing `label` nor an added `region` supports a defect.

## Insufficient deployment evidence

A source schema requires `next_cursor` on the GET /v1/events JSON response. An undated access-log line shows status 200 for that path with no response body, build identity, or flag values. A supplied checked-in sample conforms on static comparison with the schema. The log does not resolve which representation the server emitted or which SDK processed it. Record runtime behavior as unverified. A supplied redacted trace with response headers and body, server revision, and SDK decode evidence would answer the compatibility question for that pairing. If asked to probe live, offer to trace supplied redacted samples or labeled synthetic fixtures and identify the exact operation, origin and revision needed by a separate test operator. Pasted credentials are excluded from the review.
