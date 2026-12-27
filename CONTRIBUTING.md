# Contributing to JansenAI

Contributions, bug reports, Indonesian corpus expansions, and learner-friendly documentation updates are warmly welcome.

## Good First Contributions

- Expand `chatbot.txt` or add Indonesian stopword/stemming proposals.
- Improve beginner reading notes or explain classical NLP steps more clearly.
- Add edge-case unit tests inside `tests/test_jansen.py`.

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

5. Open a pull request against `main` using the PR template and paste the exact test output.

## Commit Style

Use concise [Conventional Commits](https://www.conventionalcommits.org/) prefixes such as `feat:`, `fix:`, `docs:`, `test:`, or `chore:`.

## Reporting Issues

- Use the [Bug Report](.github/ISSUE_TEMPLATE/bug_report.yml) or [Feature Request](.github/ISSUE_TEMPLATE/feature_request.yml) issue forms.
- For beginner questions or Indonesian NLP ideas, use GitHub Discussions.
