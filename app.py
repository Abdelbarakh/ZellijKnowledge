import os
from pathlib import Path
from time import perf_counter

import streamlit as st

from src.demo import demo_pdfs
from src.pdf import PDFError
from src.repository import CapacityError
from src.retrieval import MiniLMEncoder
from src.service import KnowledgeBase

ROOT = Path(__file__).parent
UPLOADS_ENABLED = os.getenv("ZELLIJ_ALLOW_UPLOADS", "0") == "1"
LOGO = ROOT / "assets" / "logo.png"
st.set_page_config(page_title="ZellijKnowledge | PDF knowledge base", page_icon=str(LOGO) if LOGO.exists() else "📚", layout="wide")
st.markdown("""
<style>
.block-container {max-width:1260px;padding-top:2rem;padding-bottom:3rem}
.st-key-metrics [data-testid="stMetric"] {min-width:0}
@media (max-width:640px) {
  .block-container {padding-top:1.75rem}
  .st-key-metrics [data-testid="stHorizontalBlock"] {flex-wrap:nowrap;gap:.45rem}
  .st-key-metrics [data-testid="stColumn"] {min-width:0;flex:1 1 0;width:0!important}
  .st-key-metrics [data-testid="stMetric"] {padding:.6rem;min-width:0}
  .st-key-metrics [data-testid="stMetricValue"] {font-size:1.4rem}
}
h1,h2,h3 {letter-spacing:-.03em}
[data-testid="stText"] {white-space:pre-wrap;overflow-wrap:anywhere}
</style>
""", unsafe_allow_html=True)

if "kb" not in st.session_state:
    st.session_state.kb = KnowledgeBase()
if "encoder" not in st.session_state:
    st.session_state.encoder = None
if "upload_key" not in st.session_state:
    st.session_state.upload_key = 0
kb = st.session_state.kb
if LOGO.exists():
    logo, heading = st.columns([1, 7], vertical_alignment="center")
    with logo:
        st.image(str(LOGO), width=96)
    with heading:
        st.title("ZellijKnowledge")
        st.caption("PDFs → searchable knowledge, with page-level evidence.")
else:
    st.title("ZellijKnowledge")
    st.caption("PDFs → searchable knowledge, with page-level evidence.")

st.caption("Session-only storage · Do not upload confidential files to a public or untrusted host.")
for level, message in st.session_state.pop("notices", []):
    getattr(st, level)(message)
docs, pages, chunks = kb.repository.stats()
with st.container(key="metrics"):
    for col, label, value in zip(st.columns(3), ["Documents", "Pages", "Passages"], [docs, pages, chunks]):
        col.metric(label, value, border=True)
library, search = st.columns([5, 7], gap="medium")

with library.container(border=True):
    st.subheader("Knowledge base")
    if not UPLOADS_ENABLED:
        st.caption("Demo mode: load sample documents. Enable uploads only in a trusted deployment.")
    files = st.file_uploader("Upload text-based PDFs", type=["pdf"], accept_multiple_files=True, disabled=not UPLOADS_ENABLED,
                             key=f"upload_{st.session_state.upload_key}", help="Up to 15 documents, max 10 MiB and 100 pages each.")
    ingest, demo = st.columns(2)
    if ingest.button("Index PDFs", type="primary", use_container_width=True, disabled=not UPLOADS_ENABLED or not files):
        notices = []
        for file in files[:15]:
            try:
                added = kb.ingest(file.name, file.getvalue())
                if added:
                    notices.append(("success", "Document indexed."))
                else:
                    notices.append(("info", "Duplicate skipped."))
            except (PDFError, CapacityError) as exc:
                notices.append(("warning", str(exc)))
        st.session_state.notices = notices
        st.session_state.upload_key += 1
        st.session_state.pop("results", None)
        st.rerun()
    if demo.button("Load demo documents", use_container_width=True):
        for name, data in demo_pdfs():
            try:
                kb.ingest(name, data)
            except CapacityError:
                st.session_state.notices = [("warning", "Knowledge base capacity reached.")]
                break
        st.session_state.pop("results", None)
        st.rerun()

with search.container(border=True):
    st.subheader("Search documents")
    if st.session_state.encoder is None:
        st.caption("Keyword ranking · TF-IDF. Enable MiniLM for meaning-based similarity (first use downloads a public model).")
        if st.button("Enable semantic search", use_container_width=True):
            with st.spinner("Loading MiniLM embeddings…"):
                try:
                    encoder = MiniLMEncoder()
                    list(encoder.embed(["model ready"]))
                    st.session_state.encoder = encoder
                    st.session_state.pop("results", None)
                    st.rerun()
                except Exception:  # noqa: BLE001 - optional external model can fail in several ways.
                    st.warning("MiniLM is unavailable. Keyword search remains available.")
    else:
        st.caption("Semantic ranking · MiniLM on CPU. Your document text is embedded in the application process.")
        if st.button("Switch to keyword ranking"):
            st.session_state.encoder = None
            st.session_state.pop("results", None)
            st.rerun()
    with st.form("search"):
        query = st.text_input("Search or ask a question", placeholder="How should we handle a defective part?", max_chars=500)
        top_k = st.slider("Maximum results", 1, 10, 5)
        submitted = st.form_submit_button("Search", type="primary", use_container_width=True)
    if submitted:
        st.session_state.pop("results", None)
        t = perf_counter()
        try:
            results = kb.search(query, top_k, st.session_state.encoder)
            st.session_state.results = (results, (perf_counter() - t) * 1000)
        except ValueError:
            st.warning("Enter a valid query, or retry with keyword ranking.")
        except Exception:  # noqa: BLE001 - optional external model can fail in several ways.
            st.warning("Search unavailable. Try keyword ranking.")
    if "results" in st.session_state:
        results, latency = st.session_state.results
        st.caption(f"{len(results)} matches · {latency:.1f} ms (includes index build if needed)")
        if not results:
            st.info("No relevant passages found. Try a different query or index more documents.")
        for hit in results:
            with st.container(border=True):
                st.text(f"{hit.passage.document} · Page {hit.passage.page}")
                st.caption(f"Similarity: {hit.score:.3f} (not a probability)")
                st.text(hit.passage.text)

with library.expander("Manage indexed documents"):
    for digest, name, count in kb.repository.documents():
        left, right = st.columns([4, 1], vertical_alignment="center")
        left.text(f"{name} · {count} pages")
        if right.button("Remove", key=digest):
            kb.remove(digest)
            st.session_state.pop("results", None)
            st.rerun()
    if st.button("Clear knowledge base"):
        kb.clear()
        st.session_state.pop("results", None)
        st.session_state.upload_key += 1
        st.rerun()
st.caption("Research prototype · No LLM-generated answers · No OCR · No external document API.")
