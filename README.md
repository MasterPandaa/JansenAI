<div align="center">
  <a href="https://github.com/MasterPandaa/JansenAI">
    <img src="assets/hero-banner.jpg" alt="JansenAI: Indonesian Conversational AI powered by NLTK, TF-IDF, and Cosine Similarity" width="100%" />
  </a>

  <br /><br />

  <p><strong>Learn how a chatbot replies without ChatGPT, API keys, or a GPU. Run one local Python script (`jansen.py`) built with NLTK, TF-IDF, and cosine similarity, and read every line yourself.</strong></p>

  <p>
    <a href="#who-is-this-for"><b>Who Is This For</b></a> &nbsp;&bull;&nbsp;
    <a href="#quickstart"><b>Quickstart</b></a> &nbsp;&bull;&nbsp;
    <a href="#how-it-works"><b>How It Works</b></a> &nbsp;&bull;&nbsp;
    <a href="#scope-and-limitations"><b>Limitations</b></a> &nbsp;&bull;&nbsp;
    <a href="#faq"><b>FAQ</b></a>
  </p>

  <p>
    <a href="https://github.com/MasterPandaa/JansenAI/actions/workflows/ci.yml"><img src="https://github.com/MasterPandaa/JansenAI/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0284C7.svg?style=flat-square" alt="License: MIT" /></a>
    <a href="#quickstart"><img src="https://img.shields.io/badge/Python-3.10%2B-0369A1.svg?style=flat-square" alt="Python 3.10+" /></a>
    <a href="#how-it-works"><img src="https://img.shields.io/badge/NLP-NLTK%20%2B%20TF--IDF-0C4A6E.svg?style=flat-square" alt="NLP: NLTK + TF-IDF" /></a>
    <a href="tests/test_jansen.py"><img src="https://img.shields.io/badge/Tests-10%20passing-10B981.svg?style=flat-square" alt="Tests: 10 passing" /></a>
    <a href="#scope-and-limitations"><img src="https://img.shields.io/badge/Execution-Local--First-151D2B.svg?style=flat-square" alt="Execution: Local-First" /></a>
  </p>
</div>

---

## Who Is This For

| Audience | What You Get | Start Here |
| :--- | :--- | :--- |
| **Students (CS / IT)** | One clean Python script demonstrating a classic retrieval chatbot before jumping into heavier NLP or thesis work. | [`jansen.py`](jansen.py) & [`Chatbot.ipynb`](Chatbot.ipynb) |
| **Junior IT** | Hands-on practice with Python virtual environments, CLI loops, text files, and automated `unittest` checks. | [Quickstart](#quickstart) |
| **Self-Taught Junior Developers** | Inspect every step from user input to reply without paid APIs, cloud accounts, or hidden framework magic. | [How It Works](#how-it-works) |
| **NLP Beginners** | Tinker with tokenization, 129 Indonesian stopwords, TF-IDF vectors, and cosine similarity on plain text. | [Quickstart](#quickstart) & [FAQ](#faq) |

---

## Why Classical NLP Still Matters

Not every first AI project needs a paid LLM API. A tiny local baseline makes every mistake obvious and fixable:

| Friction Point | Calling a Black-Box LLM API | Running `jansen.py` Locally |
| :--- | :--- | :--- |
| **Cost & setup** | Needs accounts, billing cards, API keys, and internet on every message. | Runs on CPU with Python `3.10+`, `nltk`, and `scikit-learn`. Zero keys or GPU. |
| **Transparency** | Answers come from opaque weights you cannot trace. | Every reply comes from an explicit Indonesian rule or one sentence in `chatbot.txt`. |
| **Updating knowledge** | Changing replies means prompt tweaking, RAG stacks, or fine-tuning. | Edit plain-text lines in `chatbot.txt` and re-run `python jansen.py`. |
| **Readable code** | Frameworks bury tokenization and scoring under thick wrappers. | One runnable file (`jansen.py`) and one study notebook (`Chatbot.ipynb`). |

---

## Quickstart

### Prerequisites

- Python `3.10+`
- Internet access once on first launch so NLTK downloads lightweight corpora (`punkt`, `punkt_tab`, `wordnet`, and `omw-1.4`).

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
python jansen.py
```

Prefer reading step by step in Jupyter? Open [`Chatbot.ipynb`](Chatbot.ipynb) (23 cells walking through tokenization, lemmatization, TF-IDF, and cosine similarity).

### 3. Supported commands

| Category | Sample Triggers |
| :--- | :--- |
| **Greetings** | `halo`, `hai`, `assalamualaikum`, `apa kabar`, `baik`, `udah ngopi belum`, `udah dong`, `hey` |
| **Info Q&A** | `siapa jansen`, `apa itu chatbot`, `bagaimana jansen bekerja`, `bagaimana jansen bisa berbahasa indonesia` |
| **Riddles** | `main tebak-tebakan` (reply `nyerah` or `menyerah` to reveal the answer) |
| **Facts** | `fakta`, `berikan fakta`, `fakta acak`, `fakta menarik`, `tahukah kamu` |
| **Tips** | `tips`, `berikan tips`, `saran`, `nasihat` |
| **Laughter** | `haha`, `hihi`, `hehe`, `lucu`, `wkwk`, `hoho` |
| **Exit** | `keluar`, `terimakasih`, `terima kasih` |

See [`How to Use.txt`](How%20to%20Use.txt) for the short Indonesian command cheat sheet.

### 4. Verify locally

```bash
python -m py_compile jansen.py tests/test_jansen.py
python -m unittest discover -s tests -v
```

Expected result: **`10/10` tests passing** (`Ran 10 tests ... OK`).

---

## How It Works

> **TF-IDF + Cosine Similarity in plain English:** TF-IDF gives higher weight to distinctive words instead of common fillers like "the" or "adalah". Cosine similarity then measures the angle between your message and each sentence in `chatbot.txt` to pick the closest match.

Every message hits a simple rule router first. Anything else goes to TF-IDF matching:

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

1. **Preprocessing (`LemNormalize`)**: Lowercases input, strips ASCII punctuation, splits words via NLTK `word_tokenize`, and lemmatizes tokens with `WordNetLemmatizer`.
2. **Matching (`TfidfVectorizer` + `cosine_similarity`)**: Appends the query temporarily inside a `try`/`finally` block, compares it against every sentence in `chatbot.txt`, and returns the closest line. Zero similarity returns `"Maaf! Saya tidak mengerti yang anda katakan"`.

---

## Scope and Limitations

- **Retrieval, not an LLM**: Replies come from Indonesian keyword rules, 20 riddles, 25 facts, 20 unique tips, or sentence retrieval from `chatbot.txt`. It does not generate brand-new sentences or keep multi-turn memory.
- **Mixed-language corpus**: Built-in intents, riddles, facts, and tips are Indonesian, while `chatbot.txt` holds English Wikipedia text about chatbots. English queries (such as `eliza weizenbaum` or `turing test conversation`) match `chatbot.txt` directly.
- **Lemmatization & stopwords**: `WordNetLemmatizer` targets English morphology, and `indonesian_stop_words` covers 129 alphabetical entries (`ada` through `bukannya`). Adding Indonesian stemming or more stopwords is a great beginner PR.
- **One-time NLTK download**: Chat sessions stay local with zero data sent out, though first run fetches `punkt`, `punkt_tab`, `wordnet`, and `omw-1.4` if missing locally.

---

## FAQ

<details>
<summary><b>Do I need an API key, GPU, or web server?</b></summary>
<p>No. Everything runs locally in your terminal on CPU using <code>nltk</code> and <code>scikit-learn</code>.</p>
</details>

<details>
<summary><b>Can I replace <code>chatbot.txt</code> with my own Indonesian notes?</b></summary>
<p>Yes. Put plain UTF-8 Indonesian paragraphs inside <code>chatbot.txt</code> and re-run <code>python jansen.py</code>. No retraining step is needed because TF-IDF vectors rebuild directly from the file.</p>
</details>

<details>
<summary><b>Where should I start if I am new to NLP?</b></summary>
<p>Run <code>python jansen.py</code> first to see the bot in action, then open <code>Chatbot.ipynb</code> to inspect how tokenization, lemmatization, and cosine similarity work step by step.</p>
</details>

---

## Contributing, Security and License

- **Contributions**: Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Feedback, beginner questions, and pull requests are warmly welcome.
- **Security**: Report issues privately per [`SECURITY.md`](SECURITY.md).
- **Changelog**: Track updates in [`CHANGELOG.md`](CHANGELOG.md).
- **License**: Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for full terms.

Maintained by **Muhammad Luthfi Abdillah** ([@MasterPandaa](https://github.com/MasterPandaa)) &bull; [Portfolio](https://luthfiabdl.vercel.app/) &bull; [LinkedIn](https://www.linkedin.com/in/luthfiabdl/) &bull; [Kaggle](https://www.kaggle.com/pandaa12) &bull; [Email](mailto:luthfiabd.14@gmail.com)
