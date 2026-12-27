# Changelog

All notable changes to **JansenAI** are documented in this file. The project follows [Semantic Versioning](https://semver.org/).

```mermaid
flowchart LR
    v0["Initial Prototype<br/>Chatbot.ipynb &amp; jansen.py"]
    --> v1["v1.0.0<br/>CI &amp; Tests"]
    --> v11["v1.1.0<br/>Learner Docs"]
    --> v12["v1.2.0 (Latest)<br/>Single Entrypoint &amp; Cleanup"]

    classDef default fill:#151d2b,stroke:#243044,stroke-width:1px,color:#eff3f7;
    classDef latest fill:#0c111b,stroke:#0284c7,stroke-width:1.5px,color:#5cc8ff;
    class v12 latest;
```

## [v1.2.0] - 2026-12-28

### Highlights

Consolidated the repo into a single complete entrypoint (`jansen.py`), removed personal and campus-specific Q&A entries, deduplicated wellness tips, and trimmed the README for Junior IT, students, and self-taught junior developers.

### Added & Optimized

- **Single Canonical Script (`jansen.py`)**: Promoted the fuller `jansen2.py` build (name prompt, 129 Indonesian stopwords, 20 riddles with `nyerah` loop, 25 facts, 20 unique tips, TF-IDF cosine fallback) into `jansen.py` and added `"lucu"` and `"hoho"` to `LAUGH_INPUTS`.
- **Streamlined `README.md`**: Removed the Brand Identity and Codebase at a Glance sections, focusing directly on Junior IT, CS/IT students, self-taught junior developers, and NLP beginners.
- **Updated Tests & CI (`tests/test_jansen.py`, `.github/workflows/ci.yml`)**: Consolidated into 10 unit tests covering personal-name removal, unique tips, 129 stopwords, and confirming `jansen2.py` is absent.

### Fixed & Cleaned

- **Privacy & Content Cleanup (`jansen.py`)**: Removed personal, lecturer, and campus Q&A keywords from `info_responses` and deduplicated 5 repeated entries in `TIPS`.
- **Legacy Entrypoint Removed (`jansen2.py`)**: Deleted duplicate script and updated `How to Use.txt`, `CONTRIBUTING.md`, and issue templates to reference `jansen.py` only.

---

## [v1.1.0] - 2026-12-28

### Highlights

First tagged release of **JansenAI**, polishing documentation, onboarding templates, and GitHub metadata for students, junior developers, junior AI/NLP learners, and curious everyday users.

### Added & Optimized

- **Learner-Focused `README.md`**: Added a plain-English TF-IDF + cosine similarity primer, a Who Is This For table, a Before vs. After comparison explaining why classical NLP baselines matter, and cleaner anti-slop prose with zero em-dashes.
- **Newcomer Governance (`CONTRIBUTING.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/`)**: Added good-first-contribution paths for students and clearer Q&A routing through GitHub Discussions.
- **Discovery Metadata**: Refreshed GitHub About description with a direct non-LLM curiosity hook and expanded topics from 16 to 20 tags.

### Fixed & Cleaned

- **Maintainer Portfolio Link (`README.md`)**: Updated footer link from the legacy Railway URL to `https://luthfiabdl.vercel.app/`.

---

## [v1.0.0] - 2026-12-27

### Added & Optimized

- **Vector J Brand Identity**: Added audited `assets/logo.svg`, `assets/logo-dark.svg`, and `assets/logo-mono.svg` marks (`viewBox="0 0 100 100"`, 2 vector primitives), optimized `assets/hero-banner.jpg` (`1600×686` 21:9, `166.6 KB`), and `assets/social-preview.png` (`1280×640` OpenGraph card).
- **Automated Test Suite (`tests/test_jansen.py`)**: Added 11 stdlib `unittest` checks covering corpus loading, SVG asset hygiene, greetings, info Q&A, riddles, stopword filtering, random facts/tips, and TF-IDF cosine-similarity matching/fallback (`11/11` passing).
- **GitHub Actions CI (`.github/workflows/ci.yml`)**: Added automated Python `3.11` and `3.12` matrix verification running `py_compile`, `unittest`, and local README link integrity checks on every push and pull request.
- **Reproducible Packaging**: Added `requirements.txt` (`nltk`, `scikit-learn`, `numpy`) and `.gitignore` for clean local virtual environments and Jupyter sessions.
- **Community Governance Suite**: Added `LICENSE` (MIT), `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/PULL_REQUEST_TEMPLATE.md`, and YAML issue forms to reach 100% GitHub Community Health standards.
- **Honest README Overhaul**: Replaced boilerplate documentation with a concise conversion-oriented `README.md` featuring the live CI badge, accurate architecture diagram, reproducible Quickstart, real script comparison, and explicit scope limitations.

### Fixed & Cleaned

- **Stopwords Bug (`jansen.py`)**: Removed the literal Python `Ellipsis` (`...`) from `indonesian_stop_words` so `TfidfVectorizer` receives only clean string tokens.
- **Targeted NLTK Loading & Safe Paths (`jansen.py`, `jansen2.py`)**: Replaced `nltk.download('popular')` with a local-first `_ensure_nltk_data()` helper supporting NLTK 3.9+ (`punkt_tab`) and resolved `chatbot.txt` relative to `__file__` so scripts run from any working directory.
- **Import Safety & Variable Shadowing (`jansen.py`, `jansen2.py`)**: Wrapped interactive `input()` loops inside `def main()` with `if __name__ == "__main__":`, ensured `response()` restores `sent_tokens` via `try`/`finally`, and renamed the shadowed `response` local variable in `jansen2.py` to `riddle_reply`.
- **Deprecated Assets**: Removed `assets/banner.svg` and `assets/banner-architecture.svg`, which contained inaccurate `PyTorch`, `Flask API`, and `Neural Intent` claims.
