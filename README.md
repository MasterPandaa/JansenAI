<div align="center">
  <a href="https://github.com/MasterPandaa/JansenAI">
    <img src="assets/hero-banner.jpg" alt="JansenAI — Indonesian Conversational AI powered by NLTK, TF-IDF, and Cosine Similarity" width="100%" />
  </a>

  <br /><br />

  <p><strong>Run a local Indonesian conversational chatbot powered by NLTK preprocessing, TF-IDF vectorization, and cosine similarity matching — zero cloud APIs or GPU required.</strong></p>

  <p>
    <a href="#quickstart"><b>Quickstart</b></a> &nbsp;&bull;&nbsp;
    <a href="#overview"><b>Overview</b></a> &nbsp;&bull;&nbsp;
    <a href="#architecture"><b>Architecture</b></a> &nbsp;&bull;&nbsp;
    <a href="#brand-identity"><b>Brand Identity</b></a> &nbsp;&bull;&nbsp;
    <a href="#scope-and-limitations"><b>Limitations</b></a> &nbsp;&bull;&nbsp;
    <a href="#faq"><b>FAQ</b></a>
  </p>

  <p>
    <a href="https://github.com/MasterPandaa/JansenAI/actions/workflows/ci.yml"><img src="https://github.com/MasterPandaa/JansenAI/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0284C7.svg?style=flat-square" alt="License: MIT" /></a>
    <a href="#quickstart"><img src="https://img.shields.io/badge/Python-3.10%2B-0369A1.svg?style=flat-square" alt="Python 3.10+" /></a>
    <a href="#architecture"><img src="https://img.shields.io/badge/NLP-NLTK%20%2B%20TF--IDF-0C4A6E.svg?style=flat-square" alt="NLP: NLTK + TF-IDF" /></a>
    <a href="tests/test_jansen.py"><img src="https://img.shields.io/badge/Tests-11%20passing-10B981.svg?style=flat-square" alt="Tests: 11 passing" /></a>
    <a href="#scope-and-limitations"><img src="https://img.shields.io/badge/Execution-Local--First-151D2B.svg?style=flat-square" alt="Execution: Local-First" /></a>
  </p>
</div>

---

## Overview

**JansenAI** is a lightweight, local-first command-line chatbot built with Python, **NLTK**, and **scikit-learn**. It pairs rule-based Indonesian conversational intents (greetings, Q&A, riddles, Indonesian facts, wellness tips, and laughter detection) with a classical **TF-IDF + cosine similarity** retrieval fallback over `chatbot.txt`.

### Entrypoints Compared

| File | Recommended | What It Includes |
| :--- | :--- | :--- |
| **`jansen2.py`** | Yes | Personalized name prompt, 7 info Q&A entries, 20 Indonesian riddles with stopword-filtered checking and `nyerah` give-up loop, 25 facts, 25 wellness tips (20 unique), 129 Indonesian stopwords, and TF-IDF cosine fallback. |
| **`jansen.py`** | Minimal baseline | Earlier compact CLI build with greetings, 3 info Q&A entries, 10 single-turn riddles, laughter responses, 8 stopwords, and TF-IDF cosine fallback. |
| **`Chatbot.ipynb`** | Study reference | Original 23-cell educational Jupyter notebook walking through tokenization, lemmatization, Bag-of-Words/TF-IDF, and cosine similarity in English. |

---

## Architecture

Every utterance enters a deterministic routing order before falling back to vector-space similarity matching:

```mermaid
flowchart LR
    A["User Input (CLI)"] --> B["Intent &amp; Command Router"]
    B -->|Exit / Thanks| C["Close Session"]
    B -->|Greeting / Info / Laughter| D["Rule-Based Reply"]
    B -->|Riddle / Fact / Tip| E["Interactive Module"]
    B -->|General Query| F["NLTK LemNormalize + TfidfVectorizer"]
    F --> G["Cosine Similarity over chatbot.txt"]
    G --> H["Top Match or Fallback Message"]

    classDef default fill:#151d2b,stroke:#243044,stroke-width:1px,color:#eff3f7;
    classDef gate fill:#0c111b,stroke:#0284c7,stroke-width:1.5px,color:#5cc8ff;
    class B,G gate;
```

1. **Preprocessing (`LemNormalize`)**: Lowercases text, strips ASCII punctuation, tokenizes via NLTK `word_tokenize`, and lemmatizes tokens with `WordNetLemmatizer`.
2. **Vectorization & Matching (`TfidfVectorizer` + `cosine_similarity`)**: Appends the query temporarily inside a `try`/`finally` block, computes cosine similarity against all sentences in `chatbot.txt`, and returns the closest sentence or `"Maaf! Saya tidak mengerti yang anda katakan"` when similarity is `0`.

---

## Quickstart

### Prerequisites
- Python `3.10+`
- Internet access once on first run to download lightweight NLTK corpora (`punkt`, `punkt_tab`, `wordnet`, and `omw-1.4`).

### 1. Clone and install

```bash
git clone https://github.com/MasterPandaa/JansenAI.git
cd JansenAI
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows (PowerShell):
# .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Run the chatbot

```bash
python jansen2.py
# or run the minimal baseline:
python jansen.py
```

### 3. Supported commands (`jansen2.py`)

| Category | Sample Triggers |
| :--- | :--- |
| **Greetings** | `halo`, `hai`, `assalamualaikum`, `apa kabar`, `baik`, `hey` |
| **Info Q&A** | `siapa jansen`, `apa itu chatbot`, `bagaimana jansen bekerja` |
| **Riddles** | `main tebak-tebakan` (reply `nyerah` or `menyerah` to reveal the answer) |
| **Facts** | `fakta`, `berikan fakta`, `fakta acak`, `tahukah kamu` |
| **Tips** | `tips`, `berikan tips`, `saran`, `nasihat` |
| **Laughter** | `haha`, `hihi`, `hehe`, `lucu`, `wkwk`, `hoho` |
| **Exit** | `keluar`, `terimakasih`, `terima kasih` |

See [`How to Use.txt`](How%20to%20Use.txt) for the original Indonesian quick-reference note.

### 4. Verify locally

```bash
python -m py_compile jansen.py jansen2.py tests/test_jansen.py
python -m unittest discover -s tests -v
```

Expected result: **`11/11` tests passing** (`Ran 11 tests ... OK`).

---

## Brand Identity

JansenAI uses the **Vector J** geometric monogram (`viewBox="0 0 100 100"`, 2 vector primitives, Cerulean `#0284C7` + Ice Signal `#5CC8FF` on deep obsidian `#0C111B`):

| Primary (`logo.svg`) | Dark Calibrated (`logo-dark.svg`) | Monochrome (`logo-mono.svg`) |
| :---: | :---: | :---: |
| <img src="assets/logo.svg" alt="JansenAI Vector J primary logo" width="64" height="64" /> | <img src="assets/logo-dark.svg" alt="JansenAI Vector J dark-surface logo" width="64" height="64" /> | <img src="assets/logo-mono.svg" alt="JansenAI Vector J monochrome logo" width="64" height="64" /> |

- **README Hero Banner**: [`assets/hero-banner.jpg`](assets/hero-banner.jpg) (`1600×686` 21:9 Ultra-Wide, `166.6 KB`).
- **GitHub Social Preview**: [`assets/social-preview.png`](assets/social-preview.png) (`1280×640` 2:1 OpenGraph card — upload under **Settings → General → Social preview**).

---

## Scope and Limitations

- **Retrieval, not an LLM**: Responses come from exact rule-based Indonesian intents or TF-IDF cosine similarity over static text sentences. JansenAI does not generate novel prose or maintain multi-turn semantic memory.
- **Mixed-language corpus**: Built-in intents, riddles, facts, and tips are written in Indonesian, while the fallback retrieval corpus (`chatbot.txt`) is English Wikipedia text about chatbots. English queries (such as `eliza weizenbaum` or `turing test conversation`) match `chatbot.txt` directly.
- **Lemmatization & stopwords**: `WordNetLemmatizer` targets English morphology, and `jansen2.py`'s `indonesian_stop_words` list covers 129 alphabetical entries (`ada` through `bukannya`). Expanding to full Indonesian stemming/stopwords is a great area for contributions.
- **One-time NLTK download**: No data leaves your machine during chat sessions, though first launch fetches `punkt`, `punkt_tab`, `wordnet`, and `omw-1.4` if they are not yet cached locally.

---

## Directory Structure

```text
JansenAI/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.yml
│   │   ├── config.yml
│   │   └── feature_request.yml
│   ├── workflows/
│   │   └── ci.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── assets/
│   ├── hero-banner.jpg
│   ├── logo.svg
│   ├── logo-dark.svg
│   ├── logo-mono.svg
│   └── social-preview.png
├── tests/
│   └── test_jansen.py
├── Chatbot.ipynb
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── How to Use.txt
├── LICENSE
├── README.md
├── SECURITY.md
├── _config.yml
├── chatbot.txt
├── jansen.py
├── jansen2.py
└── requirements.txt
```

---

## FAQ

<details>
<summary><b>Should I run <code>jansen.py</code> or <code>jansen2.py</code>?</b></summary>
<p>Run <code>python jansen2.py</code> for the fullest experience. It asks for your name, expands the Indonesian riddle bank to 20 items with multi-attempt checking and <code>nyerah</code> support, adds random Indonesian facts and wellness tips, and uses 129 stopwords.</p>
</details>

<details>
<summary><b>Does JansenAI require an API key, GPU, or web server?</b></summary>
<p>No. Everything runs locally in your terminal using CPU-only <code>nltk</code> and <code>scikit-learn</code>.</p>
</details>

<details>
<summary><b>Can I swap in my own Indonesian knowledge base?</b></summary>
<p>Yes. Replace or extend the plain-text paragraphs inside <code>chatbot.txt</code> (UTF-8 encoded) and re-run <code>python jansen2.py</code>. No retraining step is required because TF-IDF vectors are computed directly from the file.</p>
</details>

---

## Contributing, Security & License

- **Contributions**: Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Contributions, feedback, and issue reports are warmly welcome!
- **Security**: Report vulnerabilities privately per [`SECURITY.md`](SECURITY.md).
- **Changelog**: Track milestones in [`CHANGELOG.md`](CHANGELOG.md).
- **License**: Distributed under the **MIT License** — see [`LICENSE`](LICENSE).

Maintained by **Muhammad Luthfi Abdillah** ([@MasterPandaa](https://github.com/MasterPandaa)) &bull; [Portfolio](https://portofolio-luthfi.up.railway.app) &bull; [LinkedIn](https://www.linkedin.com/in/luthfiabdl/) &bull; [Kaggle](https://www.kaggle.com/pandaa12) &bull; [Email](mailto:luthfiabd.14@gmail.com)
