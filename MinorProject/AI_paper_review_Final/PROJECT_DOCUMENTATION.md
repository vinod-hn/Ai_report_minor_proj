# 📋 PROJECT DOCUMENTATION

## AI Literature Review System — Technical Documentation

**Version:** 1.0  
**Last Updated:** February 2026  
**Platform:** Infosys Springboard — Minor Project  

---

## Table of Contents

1. [What Has Been Completed](#1-what-has-been-completed)
2. [Major Technical Decisions](#2-major-technical-decisions)
3. [Current Capabilities](#3-current-capabilities)
4. [Known Gaps & Limitations](#4-known-gaps--limitations)
5. [Short-Term Improvements](#5-short-term-improvements)
6. [Future Roadmap](#6-future-roadmap)
7. [Production-Readiness Checklist](#7-production-readiness-checklist)
8. [Research-Grade Enhancements](#8-research-grade-enhancements)
9. [Competitive Feature Proposals](#9-competitive-feature-proposals)
10. [Comparison with Existing Tools](#10-comparison-with-existing-tools)

---

## 1. What Has Been Completed

### Milestone 1 — Foundation
- ✅ Project scaffolding and folder structure
- ✅ Semantic Scholar API integration for paper search
- ✅ Basic PDF download from open-access sources
- ✅ Initial Gradio UI prototype

### Milestone 2 — Core Pipeline
- ✅ Multi-strategy search (open access, arXiv, fallback)
- ✅ Weighted paper ranking algorithm (relevance, citations, recency, PDF availability, author reputation)
- ✅ Robust PDF downloader with host filtering and retry logic
- ✅ PyMuPDF text extraction with quality validation
- ✅ Cross-paper text analysis (statistics, key terms, readability)

### Milestone 3 — Draft Generation & Security
- ✅ Structured literature review generation (Abstract, Introduction, Methods, Results, Conclusion, References)
- ✅ APA 7th-edition reference formatting with DOI links
- ✅ Heuristic critique system with readability scoring
- ✅ Security layer (Pydantic validation, rate limiting, prompt-injection defence)
- ✅ LangGraph workflow orchestration
- ✅ Comprehensive test suite

### Milestone 4 — UI Overhaul & Export
- ✅ Professional dark-mode UI with custom CSS design system
- ✅ 8-step animated progress stepper with visual state indicators
- ✅ Tabbed literature review display (6 sections)
- ✅ PDF export via ReportLab (all sections, title page, formatted references)
- ✅ Markdown export (structured headings, metadata)
- ✅ DOCX export via python-docx
- ✅ Critique/Revise functionality
- ✅ Complete README.md and project documentation

---

## 2. Major Technical Decisions

### 2.1 Gradio over Flask/Streamlit
**Decision:** Use Gradio v4+ as the primary UI framework.  
**Rationale:**
- Built-in component library (sliders, tabs, markdown, file download)
- Native progress tracking via `gr.Progress()`
- Easy custom CSS injection for dark theme
- No separate frontend build step (React/Vue not needed)
- Academic community familiarity (Hugging Face ecosystem)

### 2.2 Template-Based Generation over LLM
**Decision:** Generate literature reviews using heuristic templates rather than calling GPT/Claude.  
**Rationale:**
- Zero API cost — no OpenAI/Anthropic billing
- No API key requirement for students/evaluators
- Deterministic, reproducible output
- Avoids LLM hallucination in academic context
- **Trade-off:** Lower writing quality vs. LLM-generated prose

### 2.3 Semantic Scholar as Primary Source
**Decision:** Use Semantic Scholar API (free tier) as the sole paper search backend.  
**Rationale:**
- Free, well-documented API with good coverage
- Returns structured metadata (citations, venue, year, abstract)
- Open-access PDF URL detection
- No paywall issues (vs. IEEE, ACM, Springer APIs)

### 2.4 3-Paper Limit
**Decision:** Analyze a maximum of 3 papers per review.  
**Rationale:**
- Ensures reliable PDF downloads within API rate limits
- Keeps review generation fast (< 5 minutes)
- Adequate for demonstrating the pipeline
- **Trade-off:** Less comprehensive than a full systematic review

### 2.5 PyMuPDF for Text Extraction
**Decision:** Use PyMuPDF (fitz) instead of pdfplumber, pdfminer, or OCR.  
**Rationale:**
- Fast, reliable, handles most academic PDF layouts
- No OCR overhead (Tesseract not needed for text-based PDFs)
- Handles columns, headers, footers reasonably well

### 2.6 ReportLab for PDF Export
**Decision:** Server-side PDF generation with ReportLab.  
**Rationale:**
- Pure Python — no external binaries (wkhtmltopdf, LaTeX, etc.)
- Fine-grained control over typography and layout
- Cross-platform compatibility

---

## 3. Current Capabilities

| Capability | Status | Quality |
|---|---|---|
| Paper search (Semantic Scholar) | ✅ Working | Good — multi-strategy, 30+ candidates |
| Paper ranking | ✅ Working | Good — weighted 5-factor scoring |
| PDF download | ✅ Working | Good — host filtering, retry, validation |
| Text extraction | ✅ Working | Good — handles most academic PDFs |
| Cross-paper analysis | ✅ Working | Basic — statistics, key terms, readability |
| Draft generation | ✅ Working | Fair — template-based, not LLM-quality |
| APA references | ✅ Working | Good — proper format with DOI |
| Heuristic critique | ✅ Working | Basic — readability, structure checks |
| PDF export | ✅ Working | Good — title page, sections, references |
| Markdown export | ✅ Working | Good — structured headings |
| DOCX export | ✅ Working | Good — headings, paragraphs |
| Dark-mode UI | ✅ Working | Professional — custom CSS design system |
| Progress tracking | ✅ Working | Visual — 8-step stepper with animations |
| Security layer | ✅ Working | Good — validation, rate limiting, logging |

---

## 4. Known Gaps & Limitations

### 4.1 Content Quality
- **No LLM integration:** Reviews are synthesized from templates, not generated by GPT/Claude. Writing quality is functional but not publication-ready.
- **No semantic understanding:** The system aggregates extracted text but does not deeply understand research methodology, findings, or contributions.
- **Limited cross-paper synthesis:** Comparative analysis is statistical, not conceptual.

### 4.2 Data Access
- **Open-access only:** Cannot retrieve papers behind paywalls (IEEE Xplore, SpringerLink, Wiley, etc.).
- **3-paper limit:** Reviews are based on at most 3 papers — insufficient for a real systematic review.
- **No full-text search:** Cannot search within paper content, only titles and abstracts.

### 4.3 Missing Features
- No citation graph or network visualization
- No LaTeX export
- No user authentication or session persistence
- No saved review history
- No multi-language support
- No figure/table extraction from PDFs
- No duplicate/plagiarism detection

### 4.4 Scalability
- Single-threaded pipeline — not designed for concurrent users
- No database — all data stored in JSON files on disk
- No caching of API responses across sessions

---

## 5. Short-Term Improvements

These improvements can be implemented within 1–2 sprints:

### 5.1 LLM Integration (Highest Impact)
- Integrate OpenAI GPT-4o or Anthropic Claude for draft generation
- Use retrieved paper text as grounded context (RAG pattern)
- Dramatically improve writing quality and synthesis depth
- Add `.env` configuration for API keys

### 5.2 Increase Paper Limit
- Allow 5–10 papers per review
- Implement parallel PDF downloads for speed
- Add progress indication per paper

### 5.3 Citation Network Visualization
- Use `networkx` + `pyvis` or `plotly` to render citation graphs
- Show which papers cite each other
- Visualize clusters and influential nodes

### 5.4 LaTeX Export
- Generate `.tex` output using `pylatex` or template strings
- Support IEEE, ACM, and custom LaTeX templates
- Auto-generate `.bib` bibliography file

### 5.5 Review History & Persistence
- Store past reviews in SQLite database
- Allow users to reload, compare, and refine previous reviews
- Add session management with unique review IDs

### 5.6 Better Error Handling in UI
- Show user-friendly error toasts instead of raw tracebacks
- Add retry buttons for failed pipeline steps
- Show partial results when some steps fail

---

## 6. Future Roadmap

### Phase 1 — LLM-Powered Intelligence (Q2 2026)
| Feature | Description |
|---|---|
| RAG-based review generation | Ground LLM output in extracted paper text |
| Abstractive summarization | Per-paper summaries before full review |
| Research gap detection | Identify under-explored areas across papers |
| Methodology comparison | Deep analysis of research methods used |

### Phase 2 — Advanced Analytics (Q3 2026)
| Feature | Description |
|---|---|
| Topic trend analysis | Track how research topics evolve over time |
| Paper quality scoring | Assess journal impact, h-index, methodology rigor |
| Figure & table extraction | Pull charts and tables from PDFs |
| Sentiment analysis | Detect positive/negative findings per paper |

### Phase 3 — Platform Features (Q4 2026)
| Feature | Description |
|---|---|
| User accounts | Login, saved reviews, collaboration |
| Multi-PDF comparison view | Side-by-side paper analysis |
| API mode | RESTful API for programmatic access |
| Batch processing | Process multiple topics in queue |
| Deployment | Docker + cloud deployment (Azure/AWS) |

### Phase 4 — Research-Grade (2027)
| Feature | Description |
|---|---|
| PRISMA compliance | Follow systematic review guidelines |
| Bias assessment | Risk of bias analysis per study |
| Meta-analysis support | Statistical pooling of quantitative results |
| Cochrane integration | Import studies from Cochrane Library |

---

## 7. Production-Readiness Checklist

To make this system production-ready, the following must be addressed:

| Area | Requirement | Status |
|---|---|---|
| **Authentication** | User login, API keys, role-based access | ❌ Not implemented |
| **Database** | PostgreSQL/MongoDB for reviews, users, papers | ❌ JSON files only |
| **Caching** | Redis for API response caching | ❌ No caching |
| **Rate Limiting** | Per-user rate limiting (not just in-memory) | ⚠️ Basic (in-memory) |
| **Error Recovery** | Graceful degradation, retry queues | ⚠️ Basic |
| **Monitoring** | Health checks, metrics, alerting | ❌ Logging only |
| **Deployment** | Docker, CI/CD, cloud hosting | ❌ Local only |
| **Testing** | Unit tests, integration tests, E2E tests | ⚠️ Basic test suite |
| **Documentation** | API docs, user guide, admin guide | ⚠️ This document |
| **Security** | HTTPS, CORS, secrets management | ⚠️ Basic validation |
| **Performance** | Async pipeline, connection pooling | ❌ Synchronous |
| **Accessibility** | WCAG 2.1 AA compliance | ❌ Not audited |

---

## 8. Research-Grade Enhancements

To be competitive as a serious academic research tool:

### 8.1 PRISMA-Compliant Workflow
- Implement PRISMA 2020 flow diagram generation
- Track inclusion/exclusion criteria at each stage
- Generate PRISMA checklist as appendix

### 8.2 Quality Assessment Tools
- Integrate CASP (Critical Appraisal Skills Programme) checklists
- Risk of bias assessment (Cochrane RoB 2)
- GRADE evidence quality rating

### 8.3 Multi-Database Search
- Add PubMed/MEDLINE integration for biomedical research
- Add arXiv API for direct preprint search
- Add CrossRef for DOI resolution and metadata enrichment

### 8.4 Reproducibility
- Save complete pipeline state for each review
- Generate methodology section describing the search strategy
- Export search parameters for replication

---

## 9. Competitive Feature Proposals

Features that would differentiate this system from existing tools:

### 9.1 Paper Quality Scoring & Credibility Analysis
- **What:** Assign a credibility score (0–100) to each paper based on journal impact factor, citation velocity, author h-index, and methodology rigor.
- **Why:** Helps users prioritize which papers to trust.
- **How:** Combine Semantic Scholar metrics with heuristic analysis of methodology section.

### 9.2 Citation Graph Visualization
- **What:** Interactive network graph showing how reviewed papers cite each other and key shared references.
- **Why:** Reveals intellectual lineage and identifies foundational papers.
- **How:** Use `networkx` for graph construction + `plotly`/`pyvis` for interactive rendering in Gradio.

### 9.3 Research Gap Detection
- **What:** Automatically identify topics mentioned as "future work" across papers but not yet addressed.
- **Why:** Helps researchers find novel research directions.
- **How:** NLP-based extraction of "future work" and "limitations" sections + cross-referencing with existing literature.

### 9.4 Topic Trend Analysis
- **What:** Visualize how a research topic has evolved over time (publication volume, citation growth, key term emergence).
- **Why:** Provides context for where the field is heading.
- **How:** Time-series analysis of Semantic Scholar metadata + term frequency charts.

### 9.5 Multi-PDF Comparison
- **What:** Side-by-side comparison table showing how papers differ in methodology, dataset, metrics, and findings.
- **Why:** The core value proposition of a systematic review.
- **How:** Structured extraction of key fields + tabular rendering in UI.

### 9.6 Export to LaTeX / Word
- **What:** One-click export to conference-ready LaTeX (IEEE, ACM templates) with `.bib` file.
- **Why:** Researchers need publication-ready output, not just Markdown.
- **How:** `pylatex` library or Jinja2 template rendering.

### 9.7 User Accounts & Saved Reviews
- **What:** Login system with review history, favorites, and collaboration.
- **Why:** Users need to iterate on reviews over multiple sessions.
- **How:** FastAPI backend + SQLite/PostgreSQL + JWT authentication.

### 9.8 Plagiarism / Redundancy Detection
- **What:** Check if review text is too similar to source papers (copy-detection).
- **Why:** Academic integrity — reviews must be original synthesis, not copy-paste.
- **How:** TF-IDF cosine similarity or sentence-transformer embeddings between generated text and source papers.

### 9.9 Benchmarking Against Existing Tools
- **What:** Formal comparison with Elicit, Consensus, SciSpace, Connected Papers, and Semantic Scholar.
- **Why:** Validates our system's unique value.

| Tool | Search | Full-Text Analysis | Auto Review | Export | Free |
|---|---|---|---|---|---|
| **Our System** | ✅ | ✅ | ✅ | PDF/MD/DOCX | ✅ |
| Elicit | ✅ | ⚠️ Partial | ❌ | CSV | Freemium |
| Consensus | ✅ | ❌ | ❌ | ❌ | Freemium |
| SciSpace | ✅ | ✅ | ⚠️ Partial | PDF | Freemium |
| Connected Papers | ✅ | ❌ | ❌ | ❌ | Free |
| Semantic Scholar | ✅ | ❌ | ❌ | ❌ | Free |

**Our advantage:** End-to-end automation from search to formatted review output — no tool in this space currently does this fully automatically for free.

---

## 10. Comparison with Existing Tools

### What We Do Better
1. **End-to-end pipeline** — single click from topic to formatted review
2. **Free and open-source** — no subscription required
3. **Multi-format export** — PDF, Markdown, DOCX
4. **Open-access focus** — ethical, no paywall circumvention
5. **Self-hosted** — data stays on your machine

### What They Do Better
1. **Elicit** — LLM-powered Q&A over papers
2. **SciSpace** — AI-assisted reading with inline explanations
3. **Connected Papers** — beautiful citation graph visualization
4. **Consensus** — claim extraction with evidence strength

### Our Path to Parity
- Integrate LLM for Q&A and better synthesis → matches Elicit
- Add citation graph visualization → matches Connected Papers
- Add claim extraction → matches Consensus
- Keep our export advantage and open-source model

---

## Appendix A — Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | Gradio v4+ | Web UI with custom CSS |
| Backend | Python 3.10+ | All business logic |
| Search API | Semantic Scholar | Paper discovery & metadata |
| PDF Processing | PyMuPDF (fitz) | Text extraction |
| Workflow | LangGraph | Pipeline orchestration |
| Validation | Pydantic v2 | Input schema validation |
| PDF Export | ReportLab | Server-side PDF generation |
| DOCX Export | python-docx | Word document generation |
| Testing | pytest | Test framework |

## Appendix B — File Manifest

| File | Lines | Purpose |
|---|---|---|
| `ui/app_modern.py` | ~650 | Dark-mode Gradio UI + export handlers |
| `modules/search_papers.py` | ~400 | Semantic Scholar search & ranking |
| `modules/download_pdf.py` | ~300 | PDF download with host filtering |
| `modules/extract_text.py` | ~200 | PyMuPDF text extraction |
| `modules/analyze_text.py` | ~350 | Cross-paper analysis |
| `modules/generate_draft.py` | ~650 | Literature review generation |
| `modules/critique_draft.py` | ~400 | Quality critique & revision |
| `modules/security.py` | ~250 | Input validation & rate limiting |
| `modules/workflow.py` | ~590 | LangGraph workflow graph |
| `tests/test_all.py` | ~200 | Test suite |
| `run.py` | ~120 | CLI entry point |

---

*This document is maintained as part of the AI Literature Review System project.*
