# ingestion_pipeline.py

from llm_extractor import LLMExtractor
from utils.schema_mapper import SchemaMapper


class GraphPipeline:
    def __init__(self, db):
        self.extractor = LLMExtractor()
        self.mapper = SchemaMapper()
        self.db = db

    def process_text(self, text: str):
        data = self.extractor.extract(text)

        entities = self.mapper.normalize_entities(data.get("entities", []))
        relations = data.get("relations", [])   

        self._store_entities(entities)
        self._store_relations(relations, entities)

    def _store_entities(self, entities):
        for e in entities:
            query = f"""
            MERGE (n:{e['type']} {{name: $value}})
            """
            self.db.run_query(query, {"value": e["value"]})

    def _store_relations(self, relations, entities):
        entity_map = {e["value"]: e["type"] for e in entities}

        for rel in relations:
            e1, r, e2 = rel

            type1 = entity_map.get(e1)
            type2 = entity_map.get(e2)

            if not type1 or not type2:
                continue

            query = f"""
            MATCH (a:{type1} {{name: $e1}})
            MATCH (b:{type2} {{name: $e2}})
            MERGE (a)-[:{r}]->(b)
            """

            self.db.run_query(query, {"e1": e1, "e2": e2})