# query_engine.py

from utils.neo4j_client import Neo4jClient
from retriever import Retriever
from traversal import GraphTraverser
from context_builder import ContextBuilder
from schema import build_schema
from utils.embedding import Embedder
import ollama 


class GraphRAGQueryEngine:

    def __init__(self):
        self.db = Neo4jClient("bolt://localhost:7687", "neo4j", "test12345")
        self.schema = build_schema()

        self.embedder = Embedder()

        self.retriever = Retriever(self.db, self.embedder)

        self.traverser = GraphTraverser(self.db, self.schema)
        self.builder = ContextBuilder()

    def answer(self, question: str):
        context = self.query(question)

        prompt = f"""
Answer the question using ONLY the context below.

Context:
{context}

Question:
{question}
"""

        response = ollama.chat(
            model="mistral:latest", 
            messages=[{"role": "user", "content": prompt}]
        )

        answer = response["message"]["content"]

        print("\n✅ Final Answer:\n")
        print(answer)

        return answer

    def query(self, question: str):
        print(f"\n❓ Query: {question}")

        # Step 1: seed nodes
        seeds = self.retriever.get_seed_nodes(question)

        all_paths = []

        # Step 2: traversal
        for seed in seeds:
            node = seed.get("n")

            if not node:
                continue

            node_name = node.get("name")
            node_type = list(node.labels)[0]

            paths = self.traverser.expand(node_name, node_type)
            all_paths.extend(paths)

        # Step 3: context
        context = self.builder.build(all_paths)

        print("\n🧠 Retrieved Context:\n")
        print(context)

        return context