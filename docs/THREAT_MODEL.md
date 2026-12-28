# Threat model

| Risk | Current mitigation | Residual risk |
| --- | --- | --- |
| Malformed PDF and resource exhaustion | File signature, size, page, extracted text and chunk limits; safe error messages; demo-only default | Parser executes in application process, limits do not guarantee isolation or bound all decompression |
| Duplicate data | SHA-256 unique index; transaction | Different encodings of identical text are not detected |
| SQL injection | Parameterized queries; fixed schema | Database file accessible to local CLI operator |
| Cross-session leakage | In-memory session repository; no shared document caches | Hosting platform and process remain trusted; no authenticated users |
| Prompt injection in documents | Extracted text displayed as literal text, no LLM or tool execution | Future RAG needs separate trust boundaries |
| Model supply chain | Fixed public model identifier, no user-chosen model or deserialization of uploaded model files | Third-party code and model artifacts still require review |
| Private content | Synthetic demos by default; no original PDF persistence; no external text API | Host receives uploads when explicitly enabled; CLI DB stores extracted text |
| Retrieval errors | Source/page labels, heuristic thresholds and no generated answer | Scores are not proof, relevant text may be missed |

Not production-ready. No antivirus or hardened PDF sandbox. Never expose uploads to anonymous users without stronger isolation and limits.
