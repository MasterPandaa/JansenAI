# Contributing to JansenAI

Contributions, bug reports, Indonesian corpus expansions, and documentation improvements are warmly welcome.

## Development Workflow

1. Fork the repository and create a branch from `main` (for example, `feat/add-indonesian-corpus` or `fix/stopword-edge-case`).
2. Set up a local virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Keep changes focused and preserve the local-first design (no undisclosed telemetry or external API keys).
4. Verify your changes before opening a pull request:

   ```bash
   python -m py_compile jansen.py jansen2.py tests/test_jansen.py
   python -m unittest discover -s tests -v
   ```

5. Open a pull request against `main` using the PR template and include exact test output.

## Commit Style

Use concise [Conventional Commits](https://www.conventionalcommits.org/) prefixes such as `feat:`, `fix:`, `docs:`, `test:`, or `chore:`.

## Reporting Issues

- Use the [Bug Report](.github/ISSUE_TEMPLATE/bug_report.yml) or [Feature Request](.github/ISSUE_TEMPLATE/feature_request.yml) issue forms.
- For general questions or ideas, use GitHub Discussions.
