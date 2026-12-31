<h1 align="center"><img src="assets/logo.png" width="82" alt="ZellijKnowledge robot with a mosaic book" valign="middle"> ZellijKnowledge</h1>
<p align="center"><strong>PDFs → searchable knowledge, with page-level evidence.</strong></p>
<p align="center">
  <a href="https://github.com/Abdelbarakh/ZellijKnowledge/actions/workflows/tests.yml"><img src="https://github.com/Abdelbarakh/ZellijKnowledge/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/ML-MiniLM%20%2B%20TF--IDF-008777" alt="MiniLM and TF-IDF">
  <img src="https://img.shields.io/badge/Streamlit-local%20UI-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/License-MIT-146659" alt="MIT">
</p>

<!-- zellij-ci-status -->
> **Working research preview — CI status (29 Dec 2026).** [Application tests passed](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52433040114); the [live browser demo](https://abdelbarakh.github.io/ZellijKnowledge/app/) is available. The **Engineering quality** badge is red because its dependency audit reports **one upstream Pillow 13.0.0 advisory** ([CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)), not because the application tests or coverage job failed. No patched release was listed at review time. [Exact failing job and technical explanation](docs/ENGINEERING.md#current-ci-status).
<!-- /zellij-ci-status -->

<!-- zellij-language-nav -->
**English** · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md) · [Türkçe](docs/README_tr.md)
<!-- /zellij-language-nav -->

**Case study:** [Engineering case study](docs/CASE_STUDY.md) · [Portfolio overview](https://abdelbarakh.github.io/case-studies/zellijknowledge/)

ZellijKnowledge is an open-source PDF knowledge base that converts text-based documents into searchable passages with precise page references.


**Zellij Studio · [Project website](https://abdelbarakh.github.io/ZellijKnowledge/)** · [Share feedback](https://github.com/Abdelbarakh/ZellijKnowledge/issues)


<!-- technical-navigation:start -->
**Engineering & technical documentation:** [Engineering quality](docs/ENGINEERING.md) · [Architecture & data flow](docs/ARCHITECTURE.md) · [Inline workflow diagram](#architecture) · [Engineering case study](docs/CASE_STUDY.md) · [Threat model](docs/THREAT_MODEL.md) · [CI & build status](https://github.com/Abdelbarakh/ZellijKnowledge/actions) · [Tests & verification](#testing-and-evaluation)
<!-- technical-navigation:end -->

<!-- platform-access:start -->
## Downloads & quick install

[![Windows: Source](docs/platform-badges/windows.svg)](#local-quick-start) [![Linux: Source](https://img.shields.io/badge/Linux-Source-555555?style=for-the-badge&logo=linux&logoColor=white)](#local-quick-start) [![macOS: Source](https://img.shields.io/badge/macOS-Source-555555?style=for-the-badge&logo=apple&logoColor=white)](#local-quick-start) [![Android: Browser](https://img.shields.io/badge/Android-Browser-21834F?style=for-the-badge&logo=android&logoColor=white)](https://abdelbarakh.github.io/ZellijKnowledge/app/) [![iOS: Browser](https://img.shields.io/badge/iOS-Browser-555555?style=for-the-badge&logo=apple&logoColor=white)](https://abdelbarakh.github.io/ZellijKnowledge/app/) [![Web: Open](https://img.shields.io/badge/Web-Open-165DAB?style=for-the-badge&logo=googlechrome&logoColor=white)](https://abdelbarakh.github.io/ZellijKnowledge/app/)

- **Desktop:** [Run from source](#local-quick-start) with Python; Windows, Linux and macOS are source-based targets, not published native installers. Compatibility and test coverage vary by OS.
- **Mobile / Web:** [Open the browser edition](https://abdelbarakh.github.io/ZellijKnowledge/app/) on Android, iPhone/iPad or desktop. The browser edition is not a native APK or iOS app; see the project limitations below.
- **Terminal:** the repository also provides [`cli.py`](cli.py); follow the local setup instructions.

![Google Play: Not listed](https://img.shields.io/badge/Google%20Play-Not%20listed-666666?style=for-the-badge&logo=googleplay&logoColor=white) ![App Store: Not listed](https://img.shields.io/badge/App%20Store-Not%20listed-666666?style=for-the-badge&logo=appstore&logoColor=white)

No verified store listing is linked. Store badges indicate availability status, not download buttons.
<!-- platform-access:end -->

## Why?

Document collections often contain answers hidden across hundreds of pages. ZellijKnowledge extracts bounded chunks, ranks passages, and returns their source document and page instead of inventing an answer. No paid LLM API, GPU or generated answer is required.

## Try it

1. Load the three built-in synthetic PDFs. No upload or account is required for this local demo.
2. Enter a query, e.g. **multifactor authentication**, **quarantine batch**, or **shipment tracking**.
3. Inspect the matching passage, source page and similarity score.
4. Optionally select **Enable semantic search** to download the public MiniLM model. Text embedding runs in the app process, using CPU.

The default mode is TF-IDF keyword ranking. MiniLM is an optional semantic mode; it is not a generative LLM. Failure to load the model leaves keyword search available. Scores are similarity values, not confidence probabilities.

## Features

- Multi-PDF ingestion with size, page, text and chunk bounds; duplicate detection by SHA-256.
- Page-scoped overlapping chunks. Source document and page references on every result.
- TF-IDF baseline and optional local MiniLM embeddings via FastEmbed/ONNX.
- Exact vector cosine search for a small bounded corpus without a vector database service.
- Per-browser-session, in-memory SQLite knowledge base; local CLI supports persistent SQLite.
- Remove individual documents, clear collections, inspect document and passage counts.
- Responsive Streamlit dashboard with custom light and dark themes, synthetic examples, retrieval benchmark and CI.

## Appearance

Choose **System**, **Light**, or **Dark** in the app’s top-right menu (⋮). Both custom palettes preserve the same layout and functionality.

## Screenshots

### Desktop

![ZellijKnowledge desktop dashboard](assets/dashboard.png)

### Mobile

<p align="center"><img src="assets/mobile.png" width="300" alt="ZellijKnowledge mobile dashboard"></p>

## Architecture

```mermaid
flowchart TD
    U[PDF upload or synthetic demo] --> V[Validate bytes and limits]
    V --> E[PyMuPDF text extraction]
    E --> C[Page-aware chunking]
    C --> R[(SQLite metadata and chunks)]
    Q[Search query] --> M{Ranking mode}
    R --> I[In-memory search index]
    M --> T[TF-IDF]
    M --> S[MiniLM embeddings]
    T --> I
    S --> I
    I --> K[Top matching passages]
    K --> P[Source document and page]
```

Modular monolith: UI delegates operations to the knowledge-base service; repository, PDF extraction and retrieval have distinct responsibilities. Search indices invalidate after writes and are reused otherwise. The corpus is bounded; exact cosine is deliberately simpler than FAISS for this MVP.

## Use cases

| Example | Query or goal |
| --- | --- |
| Industrial quality | Find containment or corrective-action instructions |
| IT security | Search policy manuals for MFA, access or incident response |
| University | Locate a definition or method across lecture notes |
| Logistics | Retrieve inventory and shipment procedures |
| Research | Trace matching text to a specific PDF page |

## Repository tree

```text
zellijknowledge/
├── app.py                  # Streamlit UI
├── cli.py                  # Optional persistent local knowledge base
├── evaluate.py             # Small synthetic retrieval benchmark
├── src/
│   ├── models.py           # Typed document, chunk and result objects
│   ├── pdf.py              # Bounded extraction
│   ├── repository.py       # Parameterized SQLite transactions
│   ├── retrieval.py        # Exact cosine + ranking adapters
│   ├── service.py          # Ingestion and index lifecycle
│   └── demo.py             # Synthetic PDFs
├── tests/                  # PDF, retrieval and UI regression tests
├── assets/                 # Project logo and screenshots
├── docs/                   # Architecture, threat model and evaluation
├── .github/workflows/      # Automated tests
├── .streamlit/             # UI configuration
├── requirements.txt
├── requirements-dev.txt
└── LICENSE
```

## Local quick start

Python 3.12 recommended. On Windows PowerShell, from a clone:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On Linux/macOS, substitute `python3 -m venv .venv`, `.venv/bin/python` and `export ZELLIJ_ALLOW_UPLOADS=1`. Open the URL printed by Streamlit. The default configuration is demo-only; enable arbitrary PDF uploads explicitly and only in a trusted environment. MiniLM may require a public model download on first use.

Persistent local CLI (the database contains extracted text, so keep it private):

```bash
python cli.py --db knowledge.db ingest ./manual.pdf
python cli.py --db knowledge.db search "quality inspection"
python cli.py --db knowledge.db search "how do we inspect parts?" --semantic
```

## Testing and evaluation

```bash
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m pytest -q
python evaluate.py
python evaluate.py --semantic
```

The test suite covers malformed, encrypted, blank and oversized PDFs, limits, page provenance, duplicates, SQLite safety, persistent reopening, cache invalidation, isolated sessions, ranking contracts and Streamlit UI. Semantic vector plumbing is tested with a deterministic fake encoder; the real MiniLM model was also downloaded and evaluated locally. A manual GitHub workflow can rerun the model benchmark. Both modes were evaluated on the same six synthetic queries:

| Ranking | Recall@1 | Recall@3 | MRR@3 | Total index + query time |
| --- | ---: | ---: | ---: | ---: |
| [TF-IDF](docs/evaluation.json) | 100% | 100% | 1.00 | 5.00 ms |
| [MiniLM](docs/evaluation-semantic.json) | 83.3% | 83.3% | 0.83 | 69.33 ms |

The MiniLM result excludes model download/loading; one relevant page was missed by the semantic threshold. These queries intentionally match demo contents and favor exact-word retrieval. Small synthetic results cannot establish production accuracy or superiority of either method.

## Deployment

Deploy `app.py` from the main branch via Streamlit Community Cloud or another Python host. Keep demo-only mode on for public previews. No confidential files should be uploaded to a public demo. Hosting and access control are separate from source-code publication. The hosted app may need more memory/network access for MiniLM.

## Limitations and security

No OCR, no LLM answer generation, no user authentication, no production sandbox for malicious PDFs. The web app stores extracted text only in its session; CLI persistence is opt-in. The app does not intentionally run embedded PDF scripts or send document text to a model API. Model download requires an external connection. See the [threat model](docs/THREAT_MODEL.md) and [architecture](docs/ARCHITECTURE.md).

## License

MIT for this repository's original code. Third-party dependencies and model weights have their own licenses; review them before redistribution or deployment.

## Website and browser edition

**[Launch the interactive browser edition](https://abdelbarakh.github.io/ZellijKnowledge/app/)** — no installation or account required. This is a separate, browser-native implementation of the project's core workflow. It does not run the Python backend; the original full application is unchanged. See the browser page for feature differences.

[Public project showcase](https://abdelbarakh.github.io/ZellijKnowledge/) presents actual screenshots and installation instructions. GitHub Pages serves static content only; run the Python application locally as documented above.


## Preview releases

[Public pre-releases and source archives](https://github.com/Abdelbarakh/ZellijKnowledge/releases) · [Release notes](docs/RELEASE_PREVIEW.md). The animated screenshot preview, when published, is attached to the pre-release; the browser application remains available from the live demo link above.

## Engineering & contribution

[![Engineering quality](https://github.com/Abdelbarakh/ZellijKnowledge/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/ZellijKnowledge/actions/workflows/engineering-quality.yml)

[Architecture](docs/ARCHITECTURE.md) · [Engineering checks](docs/ENGINEERING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

The workflow badge reflects the aggregate result, including dependency auditing. See [current CI status and known advisory](docs/ENGINEERING.md#current-ci-status) for the exact failing job and verified passing checks. This remains a research preview.


## Portfolio review

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijknowledge/) · [QA snapshot and limitations](docs/CASE_STUDY.md#portfolio-qa-snapshot--29-december-2026) · [Current CI and deployments](https://github.com/Abdelbarakh/ZellijKnowledge/actions)
