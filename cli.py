# cli.py

import argparse
from ingest_pdf import ingest_pdf
from query_engine import GraphRAGQueryEngine


def main():
    parser = argparse.ArgumentParser(description="GraphRAG CLI")

    parser.add_argument("--mode", choices=["ingest", "query"], required=True)
    parser.add_argument("--file", help="Path to PDF file")
    parser.add_argument("--question", help="Query question")

    args = parser.parse_args()

    if args.mode == "ingest":
        if not args.file:
            print("❌ Please provide --file")
            return
        ingest_pdf(args.file)

    elif args.mode == "query":
        if not args.question:
            print("❌ Please provide --question")
            return

        engine = GraphRAGQueryEngine()
        engine.answer(args.question)


if __name__ == "__main__":
    main()