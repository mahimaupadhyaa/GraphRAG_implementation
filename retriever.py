# retriever.py (UPGRADED)

class Retriever:
    def __init__(self, db, embedder):
        self.db = db
        self.embedder = embedder

    def get_seed_nodes(self, query: str):
        query_embedding = self.embedder.encode(query)

        cypher = """
        MATCH (n)
        RETURN n LIMIT 10
        """

        result = self.db.run_query(cypher)

        nodes = [record for record in result]

        return nodes[:5]