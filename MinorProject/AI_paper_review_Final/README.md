# 🎓 AI Literature Review System

> **Automated systematic literature review** — from topic to publication-ready document in minutes.

Search, download, analyze, and synthesize open-access research papers into a structured academic literature review with APA 7th-edition references, all through a modern dark-mode web interface.

---

## 📌 Project Overview & Motivation

Conducting a literature review is one of the most time-consuming steps in academic research. Researchers must manually search databases, screen papers, extract key information, and synthesize findings — a process that can take days or weeks.

**AI Literature Review System** automates this end-to-end pipeline:

| Manual Step | Our Automation |
|---|---|
| Search databases | Multi-strategy Semantic Scholar queries |
| Screen & rank papers | Weighted scoring (relevance, citations, recency) |
| Download full texts | Smart open-access PDF downloader with retry logic |
| Read & extract info | PyMuPDF text extraction with n-gram analysis |
| Write the review | Structured draft generation (Abstract → Conclusion) |
| Quality check | Heuristic critique with readability scoring |
| Format references | APA 7th edition with DOI links |
| Export | PDF, Markdown, and DOCX export |

---

## ✨ Key Features

- 🔍 **Multi-strategy paper search** — queries Semantic Scholar with open-access, arXiv, and fallback strategies
- 📊 **Weighted paper ranking** — relevance (30%), citations (25%), recency (20%), PDF availability (15%), author reputation (10%)
- ⬇️ **Robust PDF downloads** — prefers arXiv/open-access hosts, blocks paywalled domains, retries with exponential backoff
- 📄 **Text extraction** — PyMuPDF-based extraction with quality validation
- 🔬 **Cross-paper analysis** — statistical comparison, key-term extraction, readability metrics
- ✍️ **Structured draft generation** — Abstract, Introduction, Methods, Results, Conclusion, References
- 📝 **Heuristic critique** — readability scoring, structure analysis, improvement suggestions
- 📤 **Multi-format export** — PDF (ReportLab), Markdown, DOCX (python-docx)
- 🌙 **Professional dark-mode UI** — Gradio-based with custom CSS, progress stepper, tabbed sections
- 🔒 **Security layer** — input validation (Pydantic), rate limiting, prompt-injection defence, audit logging
- 🔄 **LangGraph workflow orchestration** — directed-graph pipeline with state management

---

## 🏗️ System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                     Web UI (Gradio)                          │
│  Topic Input → Parameters → Run → Progress → Tabbed Results │
│  Export: PDF · Markdown · DOCX                               │
└────────────────────────┬─────────────────────────────────────┘
                         │
┌────────────────────────▼─────────────────────────────────────┐
│                  Pipeline Orchestrator                        │
│            (LangGraph directed workflow graph)                │
│                                                              │
│  ┌────────┐  ┌──────┐  ┌──────────┐  ┌─────────┐            │
│  │ Search │→ │ Rank │→ │ Download │→ │ Extract │            │
│  └────────┘  └──────┘  └──────────┘  └─────────┘            │
│       │                                    │                 │
│       ▼                                    ▼                 │
│  ┌─────────┐  ┌───────┐  ┌──────────┐  ┌────────┐           │
│  │ Analyze │→ │ Write │→ │ Critique │→ │ Export │           │
│  └─────────┘  └───────┘  └──────────┘  └────────┘           │
└──────────────────────────────────────────────────────────────┘
                         │
┌────────────────────────▼─────────────────────────────────────┐
│              External Services & Storage                     │
│  • Semantic Scholar API    • data/pdfs/                      │
│  • arXiv / open-access     • data/extracted/                 │
│  • PDF hosting servers     • data/metadata/ (JSON)           │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔄 How the Pipeline Works

| Step | Module | Description |
|------|--------|-------------|
| 1. **Search** | `search_papers.py` | Multi-strategy Semantic Scholar queries (open access + arXiv + fallback) |
| 2. **Rank** | `search_papers.py` | Weighted scoring: relevance, citations, recency, PDF availability, author rep |
| 3. **Download** | `download_pdf.py` | Smart PDF download with host filtering, HTML sniffing, retry logic |
| 4. **Extract** | `extract_text.py` | PyMuPDF text extraction with quality validation |
| 5. **Analyze** | `analyze_text.py` | Cross-paper statistics, key terms, readability metrics |
| 6. **Write** | `generate_draft.py` | Generate Abstract, Introduction, Methods, Results, Conclusion, References |
| 7. **Critique** | `critique_draft.py` | Heuristic quality assessment with improvement suggestions |
| 8. **Export** | `app_modern.py` | PDF (ReportLab), Markdown, DOCX output |

---

## 📁 Folder Structure

```
AI_paper_review_Final/
├── ui/
│   └── app_modern.py          # Dark-mode Gradio web interface
├── modules/
│   ├── search_papers.py       # Semantic Scholar search + ranking
│   ├── download_pdf.py        # PDF download with validation
│   ├── extract_text.py        # PDF → text extraction
│   ├── analyze_text.py        # Text statistics & analysis
│   ├── generate_draft.py      # Literature review generation
│   ├── critique_draft.py      # Quality critique & revision
│   ├── security.py            # Input validation & rate limiting
│   └── workflow.py            # LangGraph pipeline orchestration
├── scripts/
│   ├── check_imports.py       # Dependency checker
│   └── quick_check.py         # Lightweight pipeline test
├── data/
│   ├── pdfs/                  # Downloaded PDF files
│   ├── extracted/             # Extracted text files
│   ├── metadata/              # JSON metadata (papers, drafts, critiques)
│   └── logs/                  # Application & security logs
├── tests/
│   └── test_all.py            # Comprehensive test suite
├── requirements.txt           # Python dependencies
├── run.py                     # CLI entry point
├── README.md                  # This file
├── PROJECT_DOCUMENTATION.md   # Detailed technical documentation
└── MILESTONE4_SUMMARY.md      # Milestone summary
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.10+** (tested on 3.10 – 3.13)
- **pip** (package manager)

### Step 1 — Clone & Create Virtual Environment

```bash
# Navigate to the project folder
cd AI_paper_review_Final

# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Activate (macOS / Linux)
source .venv/bin/activate
```

### Step 2 — Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3 — (Optional) Configure API Keys

```bash
# Copy the example .env and add your Semantic Scholar key (optional, increases rate limits)
cp .env.example .env
# Edit .env → SEMANTIC_SCHOLAR_API_KEY=your_key_here
```

---

## ▶️ How to Run

### Launch the Web UI (recommended)

```bash
python ui/app_modern.py
```

Then open **http://127.0.0.1:7860** in your browser.

### CLI Alternative

```bash
python run.py --ui          # Launch Flask UI
python run.py --check       # Check dependencies
python run.py --test        # Run workflow test
python run.py --run         # Run pipeline from CLI
```

### Run Tests

```bash
pytest -q tests/test_all.py
```

---

## 🖥️ Screenshots

> *Screenshots of the dark-mode interface are available in the `UI_snapshots/` directory.*

| View | Description |
|------|-------------|
| **Home** | Topic input, keyword field, paper count slider, Run button |
| **Progress** | 8-step animated progress stepper with completion indicators |
| **Results** | Tabbed literature review: Abstract · Introduction · Methods · Results · Conclusion · References |
| **Export** | One-click PDF, Markdown, and DOCX downloads |

---

## 📊 Example Use Cases

1. **Graduate student** — Enter "transformer models for NLP" → receive a structured 5-page review with APA references in under 5 minutes.
2. **Research group** — Survey "federated learning privacy" → compare methodologies across 3 top papers automatically.
3. **Course assignment** — Generate a baseline review on "reinforcement learning robotics" and refine with the built-in critique tool.

---

## ⚠️ Current Limitations

| Limitation | Details |
|---|---|
| **No LLM integration** | Draft generation uses template-based heuristics, not GPT/Claude |
| **Open-access only** | Cannot access papers behind paywalls (IEEE, Springer, etc.) |
| **3-paper cap** | Reviews are based on the top 3 downloadable papers |
| **English only** | No multilingual paper support |
| **No citation graphs** | No visualization of citation networks |
| **No user accounts** | Single-session usage, no saved history |
| **No LaTeX export** | PDF and DOCX only (no `.tex` output) |

---

## ⚙️ Environment Variables

| Variable | Default | Description |
|---|---|---|
| `SEMANTIC_SCHOLAR_API_KEY` | *(none)* | Semantic Scholar API key (optional) |
| `SEMANTIC_SCHOLAR_TIMEOUT` | `12` | Request timeout in seconds |
| `SEMANTIC_SCHOLAR_MAX_RETRIES` | `2` | Max retry attempts |
| `PDF_DOWNLOAD_TIMEOUT` | `20` | PDF download timeout |
| `PDF_DOWNLOAD_MAX_RETRIES` | `3` | PDF retry attempts |

---

## 📝 License

This project is developed for academic purposes as part of a minor project on the Infosys Springboard platform.

---

## 🙏 Acknowledgments

- [Semantic Scholar API](https://www.semanticscholar.org/product/api) for paper search & metadata
- [PyMuPDF](https://pymupdf.readthedocs.io/) for PDF text extraction
- [Gradio](https://gradio.app/) for the web interface
- [ReportLab](https://www.reportlab.com/) for PDF generation
- [LangGraph](https://langchain-ai.github.io/langgraph/) for workflow orchestration
