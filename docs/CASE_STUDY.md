# ZellijKnowledge — engineering case study

**Retrieve source passages instead of generating ungrounded answers.**

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijknowledge/) · [Browser edition](https://abdelbarakh.github.io/ZellijKnowledge/app/) · [Source at reviewed revision](https://github.com/Abdelbarakh/ZellijKnowledge/tree/c7616c7fe44b543e92c9b76409d6a5b18a61e476)

## Problem and requirements

An engineer looking for a quality procedure in multiple PDF manuals needs the relevant passage and its source page, not an unsupported generated answer.

Bound ingestion, preserve page provenance, deduplicate documents, rank passages and keep data within the selected session.

## Proposed solution and scope

A local PDF extraction and retrieval service indexes bounded page chunks in SQLite, using sparse cosine or optional MiniLM vectors.

Browser edition provides text/PDF retrieval locally (PDF parser loads from a CDN); MiniLM is only available in full Python application. Neither generates answers.

## My contribution — evidence and boundaries

The public repository is maintained under the Abdelbarakh account; reviewed commit history contains commits attributed to that account. The implementation and engineering records linked here are the verifiable portfolio contribution. The exact division of human-written, AI-assisted or other work is not independently established; no claim of sole authorship or enterprise deployment is made. [Commit history](https://github.com/Abdelbarakh/ZellijKnowledge/commits/main) · [Reviewed source](https://github.com/Abdelbarakh/ZellijKnowledge/tree/c7616c7fe44b543e92c9b76409d6a5b18a61e476).

## Architecture

**Stack:** Python · Streamlit · PyMuPDF · SQLite · scikit-learn · optional MiniLM.

```mermaid
flowchart LR
 A[Authorized PDF] --> B[Bounded page extraction]
 B --> C[SQLite chunks]
 C --> D[TF-IDF or MiniLM]
 D --> E[Ranked passages and page]
```

[Detailed architecture](ARCHITECTURE.md)

## Key engineering decisions and alternatives

- Preserve page boundaries rather than merging provenance across pages.
- Exact cosine over a small capped corpus rather than adding a vector database; optional dense embeddings supplement sparse baseline.
- Avoid generative answers and paid model calls.

These are observable design tradeoffs from the implementation and documentation, not a reconstruction of undocumented historical decision meetings.

## Implementation and technical challenges

`src/pdf.py` enforces extraction bounds; `src/repository.py` uses parameterized SQL and content hashes; `src/retrieval.py` implements sparse and optional embedding ranking; `src/service.py` invalidates the search index on changes.

- Text PDF extraction with page references and deduplication
- TF-IDF default; optional local MiniLM embeddings in Python
- Session-local UI; local CLI database option

## Results and reproducibility

26 tests passed, src coverage 208/220 lines (94.55%). Six synthetic queries: TF-IDF Recall@1 and MRR@3 = 1.00; historical MiniLM = 0.8333 for both. Synthetic benchmark job passed; optional dense result is historical.

Evidence: [Engineering workflow run](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52434864062) · [Application CI run](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52434864066) · [Committed evaluation fixture/results](../docs/evaluation.json) · [Engineering details](ENGINEERING.md). These are scoped recorded results, not customer or production outcomes. A passing test does not prove security or complete application coverage. No claimed adoption, revenue or time savings.

To reproduce, clone the repository, use the reviewed revision above and execute from its root in an isolated environment. No private credentials or external sends are required for these checks.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python evaluate.py
python evaluate.py --semantic
```

Use synthetic examples and non-confidential input. Optional network-dependent functionality is outside offline test guarantees.

## Known limitations and security considerations

Small synthetic evaluation, not independent retrieval validation. No OCR, multimodal, generative answers, production isolation or calibrated confidence. Documented dependency audit remains failing.

[Security policy](../SECURITY.md) · [Engineering checks](ENGINEERING.md)

## Future improvements

Larger independent evaluation, OCR, PDF sandboxing, hybrid ranking and authenticated storage. These are proposed improvements, not shipped capabilities.

## Application evidence

![Existing application capture from project repository; synthetic/demo data](../assets/dashboard.png)

Existing application capture from the repository. It may show the full local edition rather than the separate browser implementation; it is not production evidence.


## Portfolio QA snapshot — 29 December 2026

Reviewed commit [`9366a29525bc`](https://github.com/Abdelbarakh/ZellijKnowledge/commit/9366a29525bc465dd744c29466fc4174b0f42161). These are observed workflow outcomes for that commit, not a guarantee of current or production reliability.

- [Engineering quality](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52546172952): **failure**.
- [Tests](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52546172946): **success**.
- [Demo browser screenshots](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52546172864): **success**.
- [Publish project showcase](https://github.com/Abdelbarakh/ZellijKnowledge/actions/runs/52546172867): **failure**.

The coverage/test jobs passed, but the dependency audit reported one known vulnerability in one package. The audit remains a failing gate; package identity and fixed version must be verified before remediation.

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijknowledge/) · [Engineering checks](ENGINEERING.md) · [Current Actions](https://github.com/Abdelbarakh/ZellijKnowledge/actions)
