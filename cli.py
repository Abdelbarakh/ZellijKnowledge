"""Optional persistent, local-only command-line knowledge base."""
import argparse
from pathlib import Path

from src.repository import Repository
from src.retrieval import MiniLMEncoder
from src.service import KnowledgeBase


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="knowledge.db", help="Local SQLite path; contains extracted text.")
    commands = parser.add_subparsers(dest="command", required=True)
    ingest = commands.add_parser("ingest")
    ingest.add_argument("files", nargs="+", type=Path)
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--semantic", action="store_true")
    commands.add_parser("list")
    args = parser.parse_args()
    repository = Repository(args.db)
    kb = KnowledgeBase(repository)
    try:
        if args.command == "ingest":
            from src.pdf import MAX_BYTES
            for file in args.files:
                try:
                    if file.stat().st_size > MAX_BYTES:
                        raise ValueError("PDF exceeds 10 MiB.")
                    with file.open("rb") as stream:
                        data = stream.read(MAX_BYTES + 1)
                    print(file.name, "indexed" if kb.ingest(file.name, data) else "duplicate")
                except (ValueError, OSError) as exc:
                    print(file.name, "skipped:", exc)
        elif args.command == "search":
            for hit in kb.search(args.query, encoder=MiniLMEncoder() if args.semantic else None):
                print(f"{hit.passage.document} | page {hit.passage.page} | {hit.score:.3f}")
                print(hit.passage.text)
        else:
            for _, name, pages in repository.documents():
                print(name, pages)
    finally:
        repository.close()


if __name__ == "__main__":
    main()
