# Security Policy

## Supported Versions

| Version / Branch | Supported |
| :--- | :--- |
| `main` | Yes |

## Security Model

JansenAI is a local-first Python CLI chatbot using `nltk` and `scikit-learn`. It runs without web servers, external inference APIs, user accounts, or undisclosed telemetry. On first run, it checks local NLTK data and downloads only the required language resources (`punkt`, `punkt_tab`, `wordnet`, and `omw-1.4`).

## Reporting a Vulnerability

If you discover a security issue (for example, unsafe corpus parsing, dependency vulnerability, or unexpected data egress), please **do not** open a public issue.

1. Use **GitHub Security Advisories** under the repository's **Security** tab (preferred), or
2. Email **luthfiabd.14@gmail.com** with reproduction steps, affected file/version, and impact.

You can expect an initial acknowledgment within 72 hours and a status update once the report is triaged.
