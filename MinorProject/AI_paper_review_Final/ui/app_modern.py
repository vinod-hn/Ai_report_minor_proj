"""
AI Literature Review System - Modern Academic UI (Dark Mode)
=============================================================
Clean, minimal, professional dark-mode interface for automated literature review.

Design Principles:
- Deep dark background (#0F1117)
- Elevated dark cards (#1A1D2E)
- Bright accent blue (#4F8CFF)
- Light text on dark surfaces
- Generous whitespace & academic aesthetic
"""

import os
import sys
import json
import time
import logging
import tempfile
import re
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from pathlib import Path

# Ensure project root on path
ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.chdir(ROOT)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

import gradio as gr

# Import modules
from modules.search_papers import search_papers, rank_papers, save_metadata
from modules.download_pdf import download_papers, save_download_metadata
from modules.extract_text import extract_text_for_papers
from modules.analyze_text import process_analysis
from modules.generate_draft import generate_drafts
from modules.critique_draft import critique_drafts
from urllib.parse import urlparse

# =============================================================================
# CUSTOM CSS — Dark Academic Theme
# =============================================================================

CUSTOM_CSS = """
/* ===== ROOT VARIABLES — DARK MODE ===== */
:root {
    --bg-primary:     #0F1117;
    --bg-secondary:   #161825;
    --bg-card:        #1A1D2E;
    --bg-card-hover:  #1E2235;
    --bg-elevated:    #232738;
    --accent-primary: #4F8CFF;
    --accent-secondary: #7C5CFC;
    --accent-gradient: linear-gradient(135deg, #4F8CFF 0%, #7C5CFC 100%);
    --accent-success: #34D399;
    --accent-warning: #FBBF24;
    --accent-error:   #F87171;
    --text-primary:   #E8EAF0;
    --text-secondary: #A0A5B8;
    --text-muted:     #6B7190;
    --text-on-accent: #FFFFFF;
    --border-subtle:  #2A2E42;
    --border-light:   #353952;
    --shadow-sm:  0 1px 3px rgba(0,0,0,.35);
    --shadow-md:  0 4px 12px rgba(0,0,0,.40);
    --shadow-lg:  0 12px 28px rgba(0,0,0,.50);
    --radius-sm:  8px;
    --radius-md:  12px;
    --radius-lg:  16px;
    --radius-xl:  20px;
    --transition: 0.25s cubic-bezier(.4,0,.2,1);
}

/* ===== GLOBAL ===== */
.gradio-container {
    background: var(--bg-primary) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    max-width: 1200px !important;
    margin: 0 auto !important;
    color: var(--text-primary) !important;
}

body, .dark {
    background: var(--bg-primary) !important;
}

/* ===== HEADER ===== */
.header-container {
    background: var(--accent-gradient);
    color: var(--text-on-accent);
    padding: 2.25rem 2.75rem;
    border-radius: var(--radius-xl);
    margin-bottom: 1.75rem;
    box-shadow: var(--shadow-lg), 0 0 40px rgba(79,140,255,.12);
    position: relative;
    overflow: hidden;
}

.header-container::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle at 20% 80%, rgba(255,255,255,.06) 0%, transparent 50%);
    pointer-events: none;
}

.header-title {
    font-size: 2.1rem;
    font-weight: 700;
    margin: 0 0 0.4rem 0;
    letter-spacing: -0.02em;
    color: #FFFFFF !important;
    text-shadow: 0 2px 8px rgba(0,0,0,.18);
    position: relative;
}

.header-subtitle {
    font-size: 1rem;
    opacity: 0.88;
    font-weight: 400;
    color: #E0E7FF !important;
    position: relative;
}

/* ===== CARD ===== */
.card {
    background: var(--bg-card) !important;
    border-radius: var(--radius-md) !important;
    box-shadow: var(--shadow-md) !important;
    border: 1px solid var(--border-subtle) !important;
    padding: 1.5rem !important;
    margin-bottom: 1.25rem !important;
    transition: border-color var(--transition), box-shadow var(--transition) !important;
}

.card:hover {
    border-color: var(--border-light) !important;
}

.card-title {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--accent-primary) !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 1.15rem;
    display: flex;
    align-items: center;
    gap: 0.45rem;
}

/* ===== INPUTS ===== */
.gradio-container input[type="text"],
.gradio-container textarea,
.gradio-container .input-container input,
.gradio-container .input-container textarea {
    background: var(--bg-elevated) !important;
    border: 1.5px solid var(--border-light) !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.8rem 1rem !important;
    font-size: 0.95rem !important;
    color: var(--text-primary) !important;
    transition: border-color var(--transition), box-shadow var(--transition) !important;
}

.gradio-container input[type="text"]:focus,
.gradio-container textarea:focus {
    border-color: var(--accent-primary) !important;
    box-shadow: 0 0 0 3px rgba(79,140,255,.18) !important;
    outline: none !important;
}

.gradio-container input::placeholder,
.gradio-container textarea::placeholder {
    color: var(--text-muted) !important;
}

/* Labels */
.gradio-container label,
.gradio-container .label-wrap span {
    color: var(--text-secondary) !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
}

/* Slider */
.gradio-container input[type="range"] {
    accent-color: var(--accent-primary) !important;
}

/* Number input next to slider */
.gradio-container input[type="number"] {
    background: var(--bg-elevated) !important;
    border: 1.5px solid var(--border-light) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
}

/* ===== BUTTONS ===== */
.primary-button {
    background: var(--accent-gradient) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.9rem 2.2rem !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    cursor: pointer !important;
    transition: transform var(--transition), box-shadow var(--transition) !important;
    box-shadow: var(--shadow-md), 0 0 16px rgba(79,140,255,.15) !important;
    letter-spacing: 0.01em;
}

.primary-button:hover {
    transform: translateY(-2px) !important;
    box-shadow: var(--shadow-lg), 0 0 24px rgba(79,140,255,.25) !important;
}

.primary-button:active {
    transform: translateY(0) !important;
}

.secondary-button {
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
    border: 1.5px solid var(--border-light) !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.75rem 1.5rem !important;
    font-weight: 500 !important;
    cursor: pointer !important;
    transition: all var(--transition) !important;
}

.secondary-button:hover {
    border-color: var(--accent-primary) !important;
    color: var(--accent-primary) !important;
    background: rgba(79,140,255,.08) !important;
}

/* ===== PROGRESS STEPPER ===== */
.progress-stepper {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    padding: 1.2rem 0.5rem;
    position: relative;
}

/* connector line */
.progress-stepper::before {
    content: '';
    position: absolute;
    top: 2.1rem;
    left: 5%;
    right: 5%;
    height: 2px;
    background: var(--border-light);
    z-index: 0;
}

.step {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.55rem;
    flex: 1;
    position: relative;
    z-index: 1;
}

.step-icon {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
    font-weight: 700;
    transition: all 0.4s ease;
    border: 2px solid transparent;
    color: #FFFFFF;
}

.step-pending .step-icon {
    background: var(--bg-elevated);
    color: var(--text-muted) !important;
    border-color: var(--border-light);
}

.step-active .step-icon {
    background: var(--accent-primary);
    color: #FFFFFF !important;
    border-color: var(--accent-primary);
    box-shadow: 0 0 0 4px rgba(79,140,255,.25), 0 0 16px rgba(79,140,255,.30);
    animation: stepPulse 1.8s ease-in-out infinite;
}

.step-complete .step-icon {
    background: var(--accent-success);
    color: #FFFFFF !important;
    border-color: var(--accent-success);
    box-shadow: 0 0 0 3px rgba(52,211,153,.18);
}

.step-error .step-icon {
    background: var(--accent-error);
    color: #FFFFFF !important;
    border-color: var(--accent-error);
    box-shadow: 0 0 0 3px rgba(248,113,113,.18);
}

.step-label {
    font-size: 0.7rem;
    color: var(--text-muted) !important;
    font-weight: 500;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.step-complete .step-label {
    color: var(--accent-success) !important;
}

.step-active .step-label {
    color: var(--accent-primary) !important;
}

@keyframes stepPulse {
    0%, 100% { transform: scale(1); }
    50%      { transform: scale(1.12); }
}

/* ===== TABS ===== */
.tabs-container .tab-nav,
.gradio-container .tabs .tab-nav {
    background: var(--bg-elevated) !important;
    border-radius: var(--radius-sm) !important;
    padding: 5px !important;
    gap: 4px !important;
    border: 1px solid var(--border-subtle) !important;
}

.tabs-container .tab-nav button,
.gradio-container .tabs .tab-nav button {
    border-radius: 6px !important;
    padding: 0.7rem 1.2rem !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    transition: all var(--transition) !important;
    border: none !important;
    background: transparent !important;
    color: var(--text-muted) !important;
}

.tabs-container .tab-nav button:hover,
.gradio-container .tabs .tab-nav button:hover {
    color: var(--text-primary) !important;
    background: rgba(79,140,255,.06) !important;
}

.tabs-container .tab-nav button.selected,
.gradio-container .tabs .tab-nav button.selected {
    background: var(--accent-primary) !important;
    color: #FFFFFF !important;
    box-shadow: 0 2px 8px rgba(79,140,255,.25) !important;
}

/* ===== CONTENT / MARKDOWN AREA ===== */
.content-area,
.gradio-container .prose {
    background: var(--bg-secondary) !important;
    border-radius: var(--radius-md) !important;
    padding: 1.75rem !important;
    min-height: 300px;
    max-height: 520px;
    overflow-y: auto;
    border: 1px solid var(--border-subtle) !important;
    line-height: 1.8;
    font-size: 0.9375rem;
    color: var(--text-primary) !important;
}

.content-area::-webkit-scrollbar,
.prose::-webkit-scrollbar { width: 6px; }
.content-area::-webkit-scrollbar-track,
.prose::-webkit-scrollbar-track { background: transparent; }
.content-area::-webkit-scrollbar-thumb,
.prose::-webkit-scrollbar-thumb { background: var(--border-light); border-radius: 3px; }

.content-area h1, .content-area h2, .content-area h3,
.prose h1, .prose h2, .prose h3 {
    color: var(--text-primary) !important;
    margin-top: 1.4rem;
    margin-bottom: 0.65rem;
}

.content-area h2, .prose h2 {
    font-size: 1.2rem;
    border-bottom: 1px solid var(--border-subtle);
    padding-bottom: 0.45rem;
    color: var(--accent-primary) !important;
}

.content-area p, .prose p { color: var(--text-primary) !important; margin-bottom: 0.85rem; }
.content-area em, .prose em { color: var(--text-secondary) !important; }
.content-area strong, .prose strong { color: var(--text-primary) !important; }
.content-area a, .prose a { color: var(--accent-primary) !important; }

/* ===== ACCORDION ===== */
.gradio-container .accordion {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-sm) !important;
}

.gradio-container .accordion > .label-wrap {
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
}

/* ===== FILE DOWNLOAD LINK ===== */
.gradio-container .file-preview {
    background: var(--bg-elevated) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
}

/* ===== MARKDOWN TABLES ===== */
.markdown-body table, .prose table { width: 100%; border-collapse: collapse; margin: 1rem 0; }
.markdown-body th, .markdown-body td,
.prose th, .prose td {
    padding: 0.65rem 0.85rem;
    border: 1px solid var(--border-subtle);
    text-align: left;
    color: var(--text-primary) !important;
}
.markdown-body th, .prose th {
    background: var(--bg-elevated);
    font-weight: 600;
    color: var(--accent-primary) !important;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
    .header-container { padding: 1.5rem; }
    .header-title { font-size: 1.5rem; }
    .progress-stepper { flex-wrap: wrap; gap: 0.6rem; }
    .step { flex: 0 0 24%; }
}

/* ===== HIDE FOOTER ===== */
.gradio-container footer { display: none !important; }

/* ===== BLOCK / FORM / PANEL OVERRIDES ===== */
.gradio-container .block,
.gradio-container .form,
.gradio-container .panel {
    background: transparent !important;
    border: none !important;
}
"""

# =============================================================================
# PROGRESS STATE
# =============================================================================

PIPELINE_STEPS = [
    {"id": "search",   "label": "Search",   "icon": "🔍"},
    {"id": "rank",     "label": "Rank",     "icon": "📊"},
    {"id": "download", "label": "Download", "icon": "⬇️"},
    {"id": "extract",  "label": "Extract",  "icon": "📄"},
    {"id": "analyze",  "label": "Analyze",  "icon": "🔬"},
    {"id": "write",    "label": "Write",    "icon": "✍️"},
    {"id": "critique", "label": "Critique", "icon": "📝"},
    {"id": "finalize", "label": "Complete", "icon": "✅"},
]


def create_progress_html(current_step: int, status: str = "running") -> str:
    """Generate dark-themed progress stepper HTML."""
    html = '<div class="progress-stepper">'
    for idx, step in enumerate(PIPELINE_STEPS):
        if idx < current_step:
            state_class = "step-complete"
            icon = "✓"
        elif idx == current_step:
            if status in ("running", "pending"):
                state_class = "step-active"
                icon = "●"
            elif status == "error":
                state_class = "step-error"
                icon = "✕"
            else:
                state_class = "step-complete"
                icon = "✓"
        else:
            state_class = "step-pending"
            icon = str(idx + 1)

        html += f'''
        <div class="step {state_class}">
            <div class="step-icon">{icon}</div>
            <span class="step-label">{step["label"]}</span>
        </div>'''
    html += '</div>'
    return html


# =============================================================================
# PIPELINE EXECUTION
# =============================================================================

def run_review_pipeline(
    topic: str,
    keywords: str,
    num_papers: int,
    progress=gr.Progress()
) -> Tuple[Dict, str, str, str, str, str, str, str]:
    """
    Execute the complete literature review pipeline.
    Returns: (status, progress_html, abstract, intro, methods, results, conclusion, references)
    """
    results = {
        "status": "running",
        "current_step": 0,
        "papers_found": 0,
        "papers_selected": 0,
        "errors": []
    }

    search_query = topic
    if keywords and keywords.strip():
        search_query += " " + keywords.replace(",", " ")

    PREFERRED_HOSTS = (
        "arxiv.org", "biorxiv.org", "medrxiv.org",
        "pdfs.semanticscholar.org", "s2-", "semanticscholar.org",
        "openreview.net", "core.ac.uk", "openaccess.thecvf.com",
        "aclanthology.org", "ceur-ws.org", "hal.science",
        "eprints", "researchgate.net",
    )

    BLOCKED_HOSTS = (
        "ieeexplore.ieee.org", "dl.acm.org", "link.springer.com",
        "wiley.com", "sciencedirect.com", "onlinelibrary.wiley.com",
        "tandfonline.com", "emerald.com",
    )

    def get_host(url: str) -> str:
        try:
            return urlparse(url).netloc.lower()
        except Exception:
            return ""

    def is_preferred_host(url: str) -> bool:
        host = get_host(url)
        return any(ph in host for ph in PREFERRED_HOSTS)

    def is_blocked_host(url: str) -> bool:
        host = get_host(url)
        return any(bh in host for bh in BLOCKED_HOSTS)

    def is_acceptable_pdf(p: Dict[str, Any]) -> bool:
        if not p.get("pdf_available"):
            return False
        url = p.get("pdf_url") or ""
        return bool(url) and not is_blocked_host(url)

    def pdf_priority(p: Dict[str, Any]) -> int:
        url = p.get("pdf_url") or ""
        if is_preferred_host(url) or "arxiv" in url.lower():
            return 0
        elif is_blocked_host(url):
            return 99
        return 1

    try:
        # Step 1: Search
        progress(0.1, desc="🔍 Searching for papers...")
        results["current_step"] = 0

        all_papers: List[Dict[str, Any]] = []
        seen_ids: set = set()

        search_results = search_papers(
            topic=f"{search_query} open access",
            limit=30, year_min=2018, min_citations=3
        )
        for p in search_results.get("papers", []):
            pid = p.get("paper_id")
            if pid and pid not in seen_ids:
                all_papers.append(p); seen_ids.add(pid)

        progress(0.12, desc="🔍 Searching arxiv...")
        arxiv_results = search_papers(
            topic=f"{search_query} arxiv",
            limit=20, year_min=2018, min_citations=0
        )
        for p in arxiv_results.get("papers", []):
            pid = p.get("paper_id")
            if pid and pid not in seen_ids:
                all_papers.append(p); seen_ids.add(pid)

        if len(all_papers) < 15:
            progress(0.14, desc="🔍 Fallback search...")
            fallback_results = search_papers(
                topic=search_query, limit=25, year_min=2015, min_citations=3
            )
            for p in fallback_results.get("papers", []):
                pid = p.get("paper_id")
                if pid and pid not in seen_ids:
                    all_papers.append(p); seen_ids.add(pid)

        results["papers_found"] = len(all_papers)

        if not all_papers:
            return (
                {"status": "error", "message": "No papers found"},
                create_progress_html(0, "error"),
                "No papers found for this topic.", "", "", "", "", ""
            )

        # Step 2: Rank
        progress(0.2, desc="📊 Ranking papers...")
        results["current_step"] = 1

        papers_with_pdf = [p for p in all_papers if is_acceptable_pdf(p)]
        papers_with_pdf.sort(key=pdf_priority)
        ranked_papers = rank_papers(papers_with_pdf, search_query, top_n=min(20, len(papers_with_pdf)))

        ranked_papers.sort(key=lambda p: (pdf_priority(p), -(p.get("rank", 0))))
        pdf_candidates = ranked_papers[:15] if len(ranked_papers) > 5 else ranked_papers

        if not pdf_candidates:
            return (
                {"status": "error", "message": "No papers with PDFs available"},
                create_progress_html(1, "error"),
                "No papers with downloadable PDFs found.", "", "", "", "", ""
            )

        save_metadata({
            "topic": search_query,
            "timestamp": datetime.now().isoformat(),
            "papers_found": len(all_papers),
            "papers_with_pdf": len(papers_with_pdf),
            "papers": ranked_papers
        })

        # Step 3: Download
        progress(0.35, desc="⬇️ Downloading PDFs...")
        results["current_step"] = 2

        downloaded_papers = download_papers(pdf_candidates)
        downloaded_papers.sort(key=pdf_priority)
        downloaded_papers = downloaded_papers[:3]
        results["papers_selected"] = len(downloaded_papers)

        if len(downloaded_papers) < 3:
            try:
                progress(0.4, desc="🔎 Supplemental arxiv search…")
                for sup_query in [f"{search_query} arxiv preprint", f"{search_query} open access pdf"]:
                    if len(downloaded_papers) >= 3:
                        break
                    supplemental = search_papers(topic=sup_query, limit=25, year_min=2015, min_citations=0)
                    sup_papers = supplemental.get("papers", [])
                    sup_with_pdf = sorted(
                        [p for p in sup_papers if is_acceptable_pdf(p)],
                        key=pdf_priority
                    )
                    existing_ids = {p.get("paper_id") for p in downloaded_papers}
                    sup_candidates = [p for p in sup_with_pdf if p.get("paper_id") not in existing_ids]
                    if sup_candidates:
                        needed = 3 - len(downloaded_papers)
                        more = download_papers(sup_candidates[:needed * 3])
                        if more:
                            downloaded_papers.extend(more)
                            downloaded_papers = downloaded_papers[:3]
                            results["papers_selected"] = len(downloaded_papers)
            except Exception as sup_err:
                logger.warning(f"Supplemental search error: {sup_err}")

        if not downloaded_papers:
            return (
                {"status": "partial", "message": "PDF download failed"},
                create_progress_html(2, "error"),
                "Could not download papers.", "", "", "", "", ""
            )

        # Step 4: Extract
        progress(0.5, desc="📄 Extracting text...")
        results["current_step"] = 3
        downloaded_papers = extract_text_for_papers(downloaded_papers)
        save_download_metadata(downloaded_papers, "selected_papers.json")

        # Step 5: Analyze
        progress(0.65, desc="🔬 Analyzing papers...")
        results["current_step"] = 4
        analysis = process_analysis()

        # Step 6: Write
        progress(0.8, desc="✍️ Writing literature review...")
        results["current_step"] = 5
        drafts = generate_drafts()
        review = drafts.get("literature_review", {})
        sections = review.get("sections", {})

        # Step 7: Critique
        progress(0.9, desc="📝 Critiquing draft...")
        results["current_step"] = 6
        critique_result = critique_drafts()

        # Step 8: Complete
        progress(1.0, desc="✅ Complete!")
        results["current_step"] = 7
        results["status"] = "success"

        return (
            results,
            create_progress_html(7, "complete"),
            sections.get("abstract", "Abstract not generated."),
            sections.get("introduction", "Introduction not generated."),
            sections.get("methodology_comparison", "Methods section not generated."),
            sections.get("results_synthesis", "Results section not generated."),
            sections.get("conclusion", "Conclusion not generated."),
            sections.get("references", "References not generated."),
        )

    except Exception as e:
        results["status"] = "error"
        results["errors"].append(str(e))
        return (
            results,
            create_progress_html(results["current_step"], "error"),
            f"Error: {e}", "", "", "", "", ""
        )


def run_critique_revision() -> Tuple[str, str]:
    """Run critique and return suggestions with revised content."""
    try:
        critique_result = critique_drafts()
        critique = critique_result.get("critique", {})
        revised = critique_result.get("revised_review", {})

        output = f"""## Quality Assessment

**Overall Score:** {critique.get('overall_score', 0):.0%} ({critique.get('grade', 'N/A')})

**Verdict:** {critique.get('verdict', 'No verdict available')}

### Suggestions for Improvement

"""
        for idx, suggestion in enumerate(critique.get("all_suggestions", [])[:10], 1):
            output += f"{idx}. {suggestion}\n"

        revised_text = revised.get("full_text", "No revision generated.")
        return output, revised_text
    except Exception as e:
        return f"Error during critique: {str(e)}", ""


# =============================================================================
# EXPORT FUNCTIONS — PDF / MARKDOWN / DOCX
# =============================================================================

def _safe_xml(text: str) -> str:
    """Escape XML-sensitive chars and strip markdown for ReportLab."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r'\*{1,2}', '', text)
    text = re.sub(r'#{1,3}\s*', '', text)
    text = text.replace("|", " ")
    return text


def generate_pdf_export() -> Optional[str]:
    """Generate a presentation-ready PDF with all 6 sections."""
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib.colors import HexColor
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
        from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

        drafts_path = ROOT / "data" / "metadata" / "drafts.json"
        if not drafts_path.exists():
            logger.error("drafts.json not found — run a review first.")
            return None

        with open(drafts_path, "r", encoding="utf-8") as f:
            drafts_data = json.load(f)

        review = drafts_data.get("literature_review", {})
        sections = review.get("sections", {})
        topic = review.get("topic", "Literature Review")

        output_path = ROOT / "data" / "literature_review_export.pdf"
        doc = SimpleDocTemplate(
            str(output_path), pagesize=letter,
            rightMargin=1*inch, leftMargin=1*inch,
            topMargin=1*inch, bottomMargin=1*inch
        )

        styles = getSampleStyleSheet()
        title_style = ParagraphStyle('T', parent=styles['Title'], fontSize=22, spaceAfter=20,
                                     alignment=TA_CENTER, textColor=HexColor('#1F2937'), fontName='Helvetica-Bold')
        subtitle_style = ParagraphStyle('S', parent=styles['Normal'], fontSize=11, spaceAfter=30,
                                        alignment=TA_CENTER, textColor=HexColor('#6B7280'))
        heading_style = ParagraphStyle('H', parent=styles['Heading1'], fontSize=15, spaceBefore=22,
                                       spaceAfter=10, textColor=HexColor('#1F2937'), fontName='Helvetica-Bold')
        body_style = ParagraphStyle('B', parent=styles['Normal'], fontSize=11, spaceAfter=10,
                                    alignment=TA_JUSTIFY, leading=16, textColor=HexColor('#374151'))
        ref_style = ParagraphStyle('R', parent=styles['Normal'], fontSize=9.5, spaceAfter=6,
                                   leftIndent=36, firstLineIndent=-36, textColor=HexColor('#4B5563'), leading=13)

        story = []
        story.append(Spacer(1, 2*inch))
        story.append(Paragraph("Literature Review", title_style))
        story.append(Paragraph(_safe_xml(topic.title()), subtitle_style))
        story.append(Spacer(1, 0.4*inch))
        story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')}", subtitle_style))
        story.append(Paragraph(f"Papers Reviewed: {review.get('papers_count', 0)}", subtitle_style))
        story.append(PageBreak())

        SECTION_ORDER = [
            ("abstract", "Abstract"),
            ("introduction", "Introduction"),
            ("methodology_comparison", "Methods"),
            ("results_synthesis", "Results"),
            ("conclusion", "Conclusion"),
            ("references", "References"),
        ]

        for key, title in SECTION_ORDER:
            content = sections.get(key, "")
            if not content:
                continue
            story.append(Paragraph(title, heading_style))
            if key == "references":
                for line in content.split("\n"):
                    line = line.strip()
                    if line and not line.startswith("-"):
                        story.append(Paragraph(_safe_xml(line), ref_style))
            else:
                for para in content.split("\n\n"):
                    para = para.strip()
                    if para and not para.startswith("|") and not para.startswith("-"):
                        story.append(Paragraph(_safe_xml(para), body_style))
            story.append(Spacer(1, 0.15*inch))

        doc.build(story)
        logger.info(f"PDF exported → {output_path}")
        return str(output_path)

    except ImportError as ie:
        logger.error(f"PDF export failed — missing library: {ie}")
        return None
    except Exception as e:
        logger.error(f"PDF generation error: {e}")
        return None


def generate_markdown_export() -> Optional[str]:
    """Generate a well-structured Markdown file with all sections."""
    try:
        drafts_path = ROOT / "data" / "metadata" / "drafts.json"
        if not drafts_path.exists():
            logger.error("drafts.json not found — run a review first.")
            return None

        with open(drafts_path, "r", encoding="utf-8") as f:
            drafts_data = json.load(f)

        review = drafts_data.get("literature_review", {})
        sections = review.get("sections", {})
        topic = review.get("topic", "Research Topic")

        lines = [
            f"# Literature Review: {topic.title()}", "",
            f"**Generated:** {datetime.now().strftime('%B %d, %Y')}  ",
            f"**Papers Reviewed:** {review.get('papers_count', 0)}", "",
            "---", "",
        ]

        for key, title in [
            ("abstract", "Abstract"), ("introduction", "Introduction"),
            ("methodology_comparison", "Methods"), ("results_synthesis", "Results"),
            ("conclusion", "Conclusion"), ("references", "References"),
        ]:
            content = sections.get(key, "")
            if not content:
                continue
            lines += [f"## {title}", "", content.strip(), "", "---", ""]

        output_path = ROOT / "data" / "literature_review_export.md"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        logger.info(f"Markdown exported → {output_path}")
        return str(output_path)

    except Exception as e:
        logger.error(f"Markdown export error: {e}")
        return None


def generate_docx_export() -> Optional[str]:
    """Generate a DOCX file with all sections."""
    try:
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH

        drafts_path = ROOT / "data" / "metadata" / "drafts.json"
        if not drafts_path.exists():
            return None

        with open(drafts_path, "r", encoding="utf-8") as f:
            drafts_data = json.load(f)

        review = drafts_data.get("literature_review", {})
        sections = review.get("sections", {})
        topic = review.get("topic", "Literature Review")

        doc_obj = Document()
        t = doc_obj.add_heading(f"Literature Review: {topic.title()}", 0)
        t.alignment = WD_ALIGN_PARAGRAPH.CENTER
        m = doc_obj.add_paragraph()
        m.alignment = WD_ALIGN_PARAGRAPH.CENTER
        m.add_run(f"Generated: {datetime.now().strftime('%B %d, %Y')}\n")
        m.add_run(f"Papers Reviewed: {review.get('papers_count', 0)}")
        doc_obj.add_paragraph()

        for key, title in [
            ("abstract", "Abstract"), ("introduction", "Introduction"),
            ("methodology_comparison", "Methods"), ("results_synthesis", "Results"),
            ("conclusion", "Conclusion"), ("references", "References"),
        ]:
            content = sections.get(key, "")
            if not content:
                continue
            doc_obj.add_heading(title, 1)
            clean = re.sub(r'[#*|]', '', content)
            for para in clean.split("\n\n"):
                para = para.strip()
                if para and not para.startswith("-"):
                    doc_obj.add_paragraph(para)

        output_path = ROOT / "data" / "literature_review_export.docx"
        doc_obj.save(str(output_path))
        logger.info(f"DOCX exported → {output_path}")
        return str(output_path)

    except ImportError:
        return None
    except Exception as e:
        logger.error(f"DOCX export error: {e}")
        return None


# ---- Gradio button handlers ----

def export_pdf():
    path = generate_pdf_export()
    return gr.File(value=path, visible=True) if path and os.path.exists(path) else gr.File(value=None, visible=False)

def export_markdown():
    path = generate_markdown_export()
    return gr.File(value=path, visible=True) if path and os.path.exists(path) else gr.File(value=None, visible=False)

def export_docx():
    path = generate_docx_export()
    return gr.File(value=path, visible=True) if path and os.path.exists(path) else gr.File(value=None, visible=False)


# =============================================================================
# GRADIO APPLICATION
# =============================================================================

DARK_THEME = gr.themes.Base(
    primary_hue=gr.themes.colors.blue,
    secondary_hue=gr.themes.colors.slate,
    neutral_hue=gr.themes.colors.slate,
).set(
    body_background_fill="#0F1117",
    body_background_fill_dark="#0F1117",
    block_background_fill="#1A1D2E",
    block_background_fill_dark="#1A1D2E",
    block_border_color="#2A2E42",
    block_border_color_dark="#2A2E42",
    block_label_text_color="#A0A5B8",
    block_label_text_color_dark="#A0A5B8",
    block_title_text_color="#E8EAF0",
    block_title_text_color_dark="#E8EAF0",
    input_background_fill="#232738",
    input_background_fill_dark="#232738",
    input_border_color="#353952",
    input_border_color_dark="#353952",
    input_placeholder_color="#6B7190",
    input_placeholder_color_dark="#6B7190",
    button_primary_background_fill="linear-gradient(135deg, #4F8CFF 0%, #7C5CFC 100%)",
    button_primary_background_fill_dark="linear-gradient(135deg, #4F8CFF 0%, #7C5CFC 100%)",
    button_primary_text_color="#FFFFFF",
    button_primary_text_color_dark="#FFFFFF",
    button_secondary_background_fill="#232738",
    button_secondary_background_fill_dark="#232738",
    button_secondary_text_color="#E8EAF0",
    button_secondary_text_color_dark="#E8EAF0",
    button_secondary_border_color="#353952",
    button_secondary_border_color_dark="#353952",
    shadow_drop="0 4px 12px rgba(0,0,0,.4)",
    shadow_drop_lg="0 12px 28px rgba(0,0,0,.5)",
)


def create_app():
    """Create the Gradio app with custom dark theme."""

    with gr.Blocks(title="AI Literature Review System") as app:

        # ── Header ──
        gr.HTML("""
        <div class="header-container">
            <h1 class="header-title">🎓 AI Literature Review System</h1>
            <p class="header-subtitle">
                Automated systematic literature review powered by Semantic Scholar &amp; intelligent analysis
            </p>
        </div>
        """)

        # ── Input ──
        with gr.Group(elem_classes=["card"]):
            gr.HTML('<div class="card-title">📝 Research Parameters</div>')
            with gr.Row():
                with gr.Column(scale=2):
                    topic_input = gr.Textbox(label="Research Topic",
                        placeholder="e.g., deep learning for medical image analysis",
                        max_lines=1, elem_classes=["input-container"])
                with gr.Column(scale=2):
                    keywords_input = gr.Textbox(label="Additional Keywords (optional)",
                        placeholder="e.g., CNN, segmentation, diagnosis",
                        max_lines=1, elem_classes=["input-container"])
            with gr.Row():
                with gr.Column(scale=2):
                    papers_slider = gr.Slider(minimum=10, maximum=20, value=15, step=1,
                        label="Number of Papers to Search")
                with gr.Column(scale=1):
                    run_button = gr.Button("▶  Run Review", variant="primary",
                        elem_classes=["primary-button"])

        # ── Progress ──
        with gr.Group(elem_classes=["card"]):
            gr.HTML('<div class="card-title">📊 Progress</div>')
            progress_display = gr.HTML(value=create_progress_html(-1, "pending"), elem_id="progress-stepper")
            status_output = gr.JSON(visible=False)

        # ── Results ──
        with gr.Group(elem_classes=["card"]):
            gr.HTML('<div class="card-title">📚 Literature Review</div>')
            with gr.Tabs(elem_classes=["tabs-container"]) as result_tabs:
                with gr.TabItem("Abstract", id="tab-abstract"):
                    abstract_output = gr.Markdown("*Run a review to generate content…*", elem_classes=["content-area"])
                with gr.TabItem("Introduction", id="tab-intro"):
                    intro_output = gr.Markdown("*Run a review to generate content…*", elem_classes=["content-area"])
                with gr.TabItem("Methods", id="tab-methods"):
                    methods_output = gr.Markdown("*Run a review to generate content…*", elem_classes=["content-area"])
                with gr.TabItem("Results", id="tab-results"):
                    results_output = gr.Markdown("*Run a review to generate content…*", elem_classes=["content-area"])
                with gr.TabItem("Conclusion", id="tab-conclusion"):
                    conclusion_output = gr.Markdown("*Run a review to generate content…*", elem_classes=["content-area"])
                with gr.TabItem("References", id="tab-refs"):
                    refs_output = gr.Markdown("*Run a review to generate content…*", elem_classes=["content-area"])

        # ── Actions ──
        with gr.Group(elem_classes=["card"]):
            gr.HTML('<div class="card-title">📤 Export &amp; Actions</div>')
            with gr.Row():
                critique_btn = gr.Button("🔄 Critique / Revise", variant="secondary", elem_classes=["secondary-button"])
                pdf_btn = gr.Button("📄 Download PDF", variant="secondary", elem_classes=["secondary-button"])
                md_btn = gr.Button("📝 Download Markdown", variant="secondary", elem_classes=["secondary-button"])
                docx_btn = gr.Button("📑 Download DOCX", variant="secondary", elem_classes=["secondary-button"])
            pdf_file = gr.File(visible=False, label="PDF Download")
            md_file = gr.File(visible=False, label="Markdown Download")
            docx_file = gr.File(visible=False, label="DOCX Download")
            with gr.Accordion("Critique Results", open=False):
                critique_output = gr.Markdown(value="")
                revised_output = gr.Markdown(value="")

        # ── Event Handlers ──
        run_button.click(
            fn=run_review_pipeline,
            inputs=[topic_input, keywords_input, papers_slider],
            outputs=[status_output, progress_display, abstract_output, intro_output,
                     methods_output, results_output, conclusion_output, refs_output],
            show_progress="full"
        )
        critique_btn.click(fn=run_critique_revision, inputs=[], outputs=[critique_output, revised_output])
        pdf_btn.click(fn=export_pdf, inputs=[], outputs=[pdf_file])
        md_btn.click(fn=export_markdown, inputs=[], outputs=[md_file])
        docx_btn.click(fn=export_docx, inputs=[], outputs=[docx_file])

    return app


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🎓 AI Literature Review System")
    print("=" * 60)
    print("\n📍 Starting server…")
    print("🌐 Open: http://127.0.0.1:7861")
    print("\n💡 Press Ctrl+C to stop\n")

    app = create_app()
    app.launch(
        server_name="127.0.0.1",
        server_port=7861,
        share=False,
        show_error=True,
        css=CUSTOM_CSS,
        theme=DARK_THEME,
    )
