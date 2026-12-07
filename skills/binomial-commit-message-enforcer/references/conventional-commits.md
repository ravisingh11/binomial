# Conventional Commits 1.0

Start with a type, optionally a parenthesized noun describing a section of the codebase, optionally `!`, then `: ` and a nonempty summary. Use `feat` for a feature and `fix` for a bug fix. Other types are allowed by the specification and have no implied SemVer effect unless they declare a breaking change. A body starts after a blank line. An optional footer block starts after a blank line following the body, or following the summary when the body is absent. Trailer tokens use hyphens in place of spaces except for `BREAKING CHANGE`. Separate a token and its value with a colon and space or with a space followed by `#`. A footer value can span lines and ends at the next valid footer token and separator.

A breaking change can use `!` immediately before the header colon, a `BREAKING CHANGE: description` footer, or both. With a header marker and no breaking footer, the summary describes the break. `BREAKING-CHANGE` is synonymous as a footer token. Treat spec elements case-insensitively except for the uppercase breaking token.

A type allowlist, scope vocabulary, imperative or lowercase wording, and subject length are optional team policies. Additional types such as `docs`, `ci`, `deps`, or `security` are grammar-valid. Include each adopted additional type explicitly in any enforced allowlist.
