# Evidence and reporting

For each candidate record its trigger, supported scenario, expected behavior, impact, source locations, decisive evidence, skeptical challenge and disposition.

- **Confirmed in a run** requires a matching attested run that observed the specific failure.
- **Confirmed from source** requires a reachable supported path whose failure follows directly from the code. Include the guards and alternatives considered.
- **Unverified** applies when reachability, intent, or decisive evidence remains uncertain.
- **Disproved** requires evidence that defeats the claim. Retain the reason in the review summary where it matters.

State the reviewed snapshot, covered surfaces, exclusions and challenge provenance. List inspected source (files, diff, or supplied excerpts) and pending source separately. Use **static review pending source** when no source was inspected, **static review partial** when required source remains uninspected, and **static-reviewed** only for a scope whose relevant source was inspected. Scenario metadata alone leaves source review pending. Report runtime status independently and use **runtime-unverified** when matching trusted evidence is unavailable. Leave runtime unverified for any pending source scope until the evidence can be bound to the inspected state. Report confirmed findings first, with high-impact effects first. Use critical for catastrophic loss or a release-blocking failure, high for a broken major flow or persistent corruption, medium for material but bounded failures, and low for minor reachable defects. Note confidence and unresolved evidence separately from severity.

Source can establish redundant work. Claims about latency, throughput, timing regressions or improvements require attested measurements. Record metric, baseline, workload, environment, sampling and variability. Use comparable conditions before and after. Prefer controlled event ordering for races and distinguish a controlled outcome from a frequency estimate.

Record post-fix verification per finding with the new snapshot, exact actual command and outcome or the static reasoning used, relevant evidence, and residual risk. Verify the original trigger and adjacent affected paths. Keep partial verification visible.

Return the report in the conversation by default. If the user requests a local report file, write it only to that destination. For an explicitly scoped shared log update, preserve unrelated entries, reuse stable IDs, and merge matching root causes. A report destination does not authorize issue creation, publication, or writes elsewhere.
