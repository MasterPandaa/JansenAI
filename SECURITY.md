# Security Policy

## Supported Versions

| Version / Branch | Supported |
| :--- | :--- |
| `v1.1.x` (`main`) | Yes |

## Security Model

JansenAI is a local-first Python CLI chatbot built with `nltk` and `scikit-learn`. It runs without web servers, external inference APIs, user accounts, or undisclosed telemetry. On first launch, it checks local NLTK data and downloads only the required language resources (`punkt`, `punkt_tab`, `wordnet`, and `omw-1.4`).

## Reporting a Vulnerability

If you spot a security issue (such as unsafe corpus parsing, a vulnerable dependency, or unexpected network egress), please **do not** open a public issue.

1. Report it privately through **GitHub Security Advisories** under the repository's **Security** tab (preferred), or
2. Email **luthfiabd.14@gmail.com** with reproduction steps, affected file or version, and impact.

Expect an initial acknowledgment within 72 hours and a status update once triaged.
