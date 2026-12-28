"""Small reproducible synthetic retrieval benchmark; not production evidence."""
import argparse
import json
from time import perf_counter

from src.demo import demo_pdfs
from src.retrieval import MiniLMEncoder
from src.service import KnowledgeBase

CASES = [
    ("quarantine batch", "Factory quality handbook.pdf", 1),
    ("root cause corrective action", "Factory quality handbook.pdf", 2),
    ("multifactor authentication", "IT security guide.pdf", 1),
    ("incident response audit logs", "IT security guide.pdf", 2),
    ("reorder inventory", "Warehouse operations.pdf", 1),
    ("shipment tracking", "Warehouse operations.pdf", 2),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--semantic", action="store_true")
    args = parser.parse_args()
    encoder = MiniLMEncoder() if args.semantic else None
    kb = KnowledgeBase()
    for name, data in demo_pdfs():
        kb.ingest(name, data)
    ranks = []
    t = perf_counter()
    for query, doc, page in CASES:
        hits = kb.search(query, 3, encoder)
        ranks.append(next((i for i, hit in enumerate(hits, 1)
                           if (hit.passage.document, hit.passage.page) == (doc, page)), 0))
    print(json.dumps({
        "mode": "MiniLM" if encoder else "TF-IDF",
        "queries": len(ranks),
        "recall_at_1": sum(r == 1 for r in ranks) / len(ranks),
        "recall_at_3": sum(r > 0 for r in ranks) / len(ranks),
        "mrr_at_3": sum(1 / r if r else 0 for r in ranks) / len(ranks),
        "total_ms_including_index_build": round((perf_counter() - t) * 1000, 2),
        "ranks": ranks,
        "limitation": "Six synthetic queries, not independent production evaluation."
    }, indent=2))


if __name__ == "__main__":
    main()
