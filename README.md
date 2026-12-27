<div align="center">
  <a href="https://github.com/MasterPandaa/JansenAI">
    <img src="assets/hero-banner.jpg" alt="JansenAI: Indonesian Conversational AI powered by NLTK, TF-IDF, and Cosine Similarity" width="100%" />
  </a>

  <br /><br />

  <p><strong>How does a chatbot reply without ChatGPT, API keys, or a GPU? Run a local Indonesian Python chatbot built with NLTK, TF-IDF, and cosine similarity, and trace every line yourself.</strong></p>

  <p>
    <a href="#who-is-this-for"><b>Who Is This For</b></a> &nbsp;&bull;&nbsp;
    <a href="#quickstart"><b>Quickstart</b></a> &nbsp;&bull;&nbsp;
    <a href="#how-it-works"><b>How It Works</b></a> &nbsp;&bull;&nbsp;
    <a href="#codebase-at-a-glance"><b>Codebase</b></a> &nbsp;&bull;&nbsp;
    <a href="#brand-identity"><b>Brand Identity</b></a> &nbsp;&bull;&nbsp;
    <a href="#scope-and-limitations"><b>Limitations</b></a> &nbsp;&bull;&nbsp;
    <a href="#faq"><b>FAQ</b></a>
  </p>

  <p>
    <a href="https://github.com/MasterPandaa/JansenAI/actions/workflows/ci.yml"><img src="https://github.com/MasterPandaa/JansenAI/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0284C7.svg?style=flat-square" alt="License: MIT" /></a>
    <a href="#quickstart"><img src="https://img.shields.io/badge/Python-3.10%2B-0369A1.svg?style=flat-square" alt="Python 3.10+" /></a>
    <a href="#how-it-works"><img src="https://img.shields.io/badge/NLP-NLTK%20%2B%20TF--IDF-0C4A6E.svg?style=flat-square" alt="NLP: NLTK + TF-IDF" /></a>
    <a href="tests/test_jansen.py"><img src="https://img.shields.io/badge/Tests-11%20passing-10B981.svg?style=flat-square" alt="Tests: 11 passing" /></a>
    <a href="#scope-and-limitations"><img src="https://img.shields.io/badge/Execution-Local--First-151D2B.svg?style=flat-square" alt="Execution: Local-First" /></a>
  </p>
</div>

---

## Who Is This For

| Audience | What You Can Do With JansenAI | Start Here |
| :--- | :--- | :--- |
| **Students (CS / IT)** | Study a working retrieval chatbot in pure Python before building more complex NLP or thesis projects. | [`Chatbot.ipynb`](Chatbot.ipynb) & [How It Works](#how-it-works) |
| **Junior Developers** | See how CLI input loops, intent routing, unit tests, and GitHub Actions CI fit together in a small repo. | [`jansen2.py`](jansen2.py) & [`tests/test_jansen.py`](tests/test_jansen.py) |
| **Junior AI & NLP Learners** | Practice tokenization, stopword filtering, TF-IDF vectorization, and cosine similarity on real text files. | [Quickstart](#quickstart) & [How It Works](#how-it-works) |
| **Curious Everyday Users** | Chat locally in Indonesian with greetings, riddles, fun facts, and tips, then peek inside how it decides each reply. | [Sample Commands](#3-supported-commands-jansen2py) |
| **Educators** | Demonstrate deterministic NLP baselines without paying for API keys or waiting on cloud rate limits. | [Codebase at a Glance](#codebase-at-a-glance) |

---

## Why Classical NLP Still Matters

Not every learning project needs a giant LLM. A tiny local baseline makes every mistake visible and teachable:

| Friction Point | Calling a Black-Box LLM API | Running JansenAI Locally |
| :--- | :--- | :--- |
| **Cost & setup** | Requires accounts, billing cards, API keys, and internet on every prompt. | Runs on CPU with Python `3.10+`, `nltk`, and `scikit-learn`. Zero API keys or GPU. |
| **Transparency** | Replies come from opaque weights you cannot inspect line by line. | Every reply traces back to an explicit Indonesian rule or a sentence inside `chatbot.txt`. |
| **Editing knowledge** | Changing answers means prompt tuning, RAG plumbing, or fine-tuning. | Edit plain-text paragraphs in `chatbot.txt` and re-run `python jansen2.py`. |
| **Learning speed** | Frameworks hide tokenization and math behind layers of wrappers. | `jansen.py`, `jansen2.py`, and `Chatbot.ipynb` stay readable in one sitting. |

---

## Quickstart

### Prerequisites

- Python `3.10+`
- Internet access once on first launch so NLTK can fetch lightweight corpora (`punkt`, `punkt_tab`, `wordnet`, and `omw-1.4`).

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
# or try the minimal baseline:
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

## How It Works

> **TF-IDF + Cosine Similarity in plain English:** TF-IDF scores which words matter most in a sentence instead of treating common filler words like "the" or "adalah" as important. Cosine similarity then measures the angle between your message vector and every sentence in `chatbot.txt` to pick the closest match.

Every message follows a predictable rule router first. If no rule matches, JansenAI falls back to vector similarity:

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

1. **Preprocessing (`LemNormalize`)**: Lowercases text, strips ASCII punctuation, splits words via NLTK `word_tokenize`, and reduces inflected words with `WordNetLemmatizer`.
2. **Vectorization & Matching (`TfidfVectorizer` + `cosine_similarity`)**: Temporarily appends the query inside a `try`/`finally` block, compares it against all sentences in `chatbot.txt`, and returns the closest sentence. When similarity is `0`, it replies `"Maaf! Saya tidak mengerti yang anda katakan"`.

---

## Codebase at a Glance

### Entrypoints Compared

| File | Recommended | What It Includes |
| :--- | :--- | :--- |
| **`jansen2.py`** | Yes | Personalized name prompt, 7 info Q&A entries, 20 Indonesian riddles with stopword-filtered checking and `nyerah` give-up loop, 25 facts, 25 wellness tips (20 unique), 129 Indonesian stopwords, and TF-IDF cosine fallback. |
| **`jansen.py`** | Minimal baseline | Earlier compact CLI build with greetings, 3 info Q&A entries, 10 single-turn riddles, laughter responses, 8 stopwords, and TF-IDF cosine fallback. |
| **`Chatbot.ipynb`** | Study reference | Original 23-cell educational Jupyter notebook walking through tokenization, lemmatization, Bag-of-Words/TF-IDF, and cosine similarity in English. |

### Directory Structure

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

## Brand Identity

JansenAI uses the **Vector J** geometric monogram (`viewBox="0 0 100 100"`, 2 vector primitives, Cerulean `#0284C7` + Ice Signal `#5CC8FF` on deep obsidian `#0C111B`):

| Primary (`logo.svg`) | Dark Calibrated (`logo-dark.svg`) | Monochrome (`logo-mono.svg`) |
| :---: | :---: | :---: |
| <img src="assets/logo.svg" alt="JansenAI Vector J primary logo" width="64" height="64" /> | <img src="assets/logo-dark.svg" alt="JansenAI Vector J dark-surface logo" width="64" height="64" /> | <img src="assets/logo-mono.svg" alt="JansenAI Vector J monochrome logo" width="64" height="64" /> |

- **README Hero Banner**: [`assets/hero-banner.jpg`](assets/hero-banner.jpg) (`1600×686` 21:9 Ultra-Wide, `166.6 KB`).
- **GitHub Social Preview**: [`assets/social-preview.png`](assets/social-preview.png) (`1280×640` 2:1 OpenGraph card for **Settings > General > Social preview**).

---

## Scope and Limitations

- **Retrieval, not an LLM**: Replies come from rule-based Indonesian intents or TF-IDF cosine similarity over static text. JansenAI does not invent new sentences or remember multi-turn context.
- **Mixed-language corpus**: Built-in intents, riddles, facts, and tips are Indonesian, while the fallback knowledge file (`chatbot.txt`) contains English Wikipedia text about chatbots. English queries (such as `eliza weizenbaum` or `turing test conversation`) match `chatbot.txt` directly.
- **Lemmatization & stopwords**: `WordNetLemmatizer` targets English word roots, and `jansen2.py`'s `indonesian_stop_words` list covers 129 alphabetical entries (`ada` through `bukannya`). Full Indonesian stemming and expanded stopwords remain open for community PRs.
- **One-time NLTK download**: Chat sessions send zero data off your machine, though first run fetches `punkt`, `punkt_tab`, `wordnet`, and `omw-1.4` if missing locally.

---

## FAQ

<details>
<summary><b>Should I run <code>jansen.py</code> or <code>jansen2.py</code>?</b></summary>
<p>Start with <code>python jansen2.py</code>. It asks for your name, expands the Indonesian riddle bank to 20 items with multi-attempt checking and <code>nyerah</code> support, adds random Indonesian facts and wellness tips, and filters 129 stopwords.</p>
</details>

<details>
<summary><b>Does JansenAI need an API key, GPU, or web server?</b></summary>
<p>No. Everything runs locally in your terminal on CPU using <code>nltk</code> and <code>scikit-learn</code>.</p>
</details>

<details>
<summary><b>Can I swap in my own Indonesian knowledge base?</b></summary>
<p>Yes. Replace or extend the plain-text paragraphs inside <code>chatbot.txt</code> (UTF-8 encoded) and re-run <code>python jansen2.py</code>. No retraining is needed because TF-IDF vectors rebuild directly from the file.</p>
</details>

---

## Contributing, Security and License

- **Contributions**: Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Contributions, feedback, and issue reports are warmly welcome.
- **Security**: Report vulnerabilities privately per [`SECURITY.md`](SECURITY.md).
- **Changelog**: Track milestones in [`CHANGELOG.md`](CHANGELOG.md).
- **License**: Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for full terms.

Maintained by **Muhammad Luthfi Abdillah** ([@MasterPandaa](https://github.com/MasterPandaa)) &bull; [Portfolio](https://luthfiabdl.vercel.app/) &bull; [LinkedIn](https://www.linkedin.com/in/luthfiabdl/) &bull; [Kaggle](https://www.kaggle.com/pandaa12) &bull; [Email](mailto:luthfiabd.14@gmail.com)
