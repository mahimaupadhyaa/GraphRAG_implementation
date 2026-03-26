# traversal.py (UPGRADED)

class GraphTraverser:
    def __init__(self, db, schema):
        self.db = db
        self.schema = schema

    def expand(self, node_name, node_type):
        cypher = """
        MATCH (n {name: $name})-[r]->(m)
        RETURN n, r, m
        LIMIT 10
        """

        result = self.db.run_query(cypher, {"name": node_name})

        return result