# main.py

from utils.neo4j_client import Neo4jClient
from retriever import Retriever
from traversal import GraphTraverser
from context_builder import ContextBuilder
from reranker import Reranker


def main():
    db = Neo4jClient("bolt://localhost:7687", "neo4j", "password")

    retriever = Retriever(db)
    traverser = GraphTraverser(db)
    builder = ContextBuilder()
    reranker = Reranker()

    query = "Mumbai"

    # Step 1: Seed nodes
    seeds = retriever.get_seed_nodes(query)

    all_paths = []

    # Step 2: Traverse
    for seed in seeds:
        node = seed.get("n")
        if node and "name" in node:
            paths = traverser.expand_from_node(node["name"])
            all_paths.extend(paths)

    # Step 3: Build context
    context = builder.build_context(all_paths)

    # Step 4: Rerank
    final_context = reranker.rerank(context, query)

    print("\n=== FINAL CONTEXT ===\n")
    print(final_context)


if __name__ == "__main__":
    main()