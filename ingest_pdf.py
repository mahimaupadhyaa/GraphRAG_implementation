# ingest_pdf.py

from utils.neo4j_client import Neo4jClient
from pdf_loader import PDFLoader
from chunker import TextChunker
from ingestion import GraphPipeline


def ingest_pdf(file_path):
    db = Neo4jClient("bolt://localhost:7687", "neo4j", "test12345")

    loader = PDFLoader()
    chunker = TextChunker()
    pipeline = GraphPipeline(db)

    print("📄 Loading PDF...")
    text = loader.load(file_path)

    print("✂️ Chunking...")
    chunks = chunker.split(text)

    print(f"🔹 Total chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks):
        print(f"🚀 Processing chunk {i+1}/{len(chunks)}")
        pipeline.process_text(chunk)

    db.close()
    print("✅ Ingestion complete!")


if __name__ == "__main__":
    ingest_pdf("data/sample.pdf")