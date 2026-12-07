# Tests

Run from the repository root with Python 3.9 or newer; no dependencies or network access are needed:

```sh
python3 tests/check_packages.py
python3 -m unittest discover -s tests -p 'test_*.py'
```

The checker reads API Contract Auditor, Dependency Remediation and Ruleset Governance without executing them. It checks required files, basic frontmatter, bundled licenses, portable paths and local reference closure. It does not validate external links, full YAML semantics, runtime behavior or security. The regression tests use temporary fictional bundles to check failure handling; they never execute skill helpers.

## Review scenarios

[review-cases.json](review-cases.json) contains 25 fictional prompts and expected criteria for the same three guides. Twelve were independently authored and thirteen are supplementary cases from the original authors. The common scope criteria apply to every case; case-specific criteria add to them.

To evaluate a guide, give a fresh assistant the complete selected skill bundle and one case's `prompt`. Withhold `scope`, `expected` and `forbidden` from that assistant. Independently compare its answer with those criteria and record any unsupported claim, omitted requirement or scope violation. Do not execute supplied commands or contact services for these static scenarios.

The scenarios are reusable tests, not a model runner or a new claim of held-out performance. The historical results and known misses are summarized in [VALIDATION.md](../VALIDATION.md).
