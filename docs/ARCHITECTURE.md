# Architecture and design decisions

- **UI:** Streamlit, state scoped to the current session. Demo-only default, explicit opt-in for PDF uploads. No shared cached text, vectors or database.
- **Application service:** KnowledgeBase controls ingestion, bounded corpus and search index invalidation. Typed immutable value objects preserve document and page provenance.
- **Extraction:** PyMuPDF extracts text only, 10 MiB/file, 100 pages/file, 200,000 extracted characters/file, 350 chunks/file. Word-space normalization; 900 character chunks with 120 overlap, within one page.
- **Repository:** SQLite parameterized queries, unique content hashes, transaction on ingestion, cascade deletion, 15 documents and 1,800 chunks maximum. UI uses :memory:; CLI can write a local DB.
- **Retrieval:** TF-IDF sparse cosine baseline, optional ONNX MiniLM dense vectors. No FAISS dependency for a small bounded corpus. Exact cosine ranking with top-k and heuristic score threshold; score is never a calibrated probability. Index builds lazily and invalidates on collection changes.
- **Token budget:** No generative model calls, zero LLM token cost. Embedding model tokenization and CPU still have cost; chunking controls text length. Long passages may be truncated by the model.
- **Non-goals:** OCR, multimodal parsing, generated answers, authentication or multi-tenant production deployment.

Future: larger evaluation, OCR, better chunk tokenization, hybrid ranking, stronger PDF isolation and authenticated storage.

## Data flow

```mermaid
flowchart LR
  A[Demo PDF or authorized input] --> B[Bounded text extraction]
  B --> C[Local chunk repository]
  C --> D[TF-IDF or optional MiniLM]
  D --> E[Ranked evidence with page]
```
