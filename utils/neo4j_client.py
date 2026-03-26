# schema.py

from dataclasses import dataclass
from typing import List, Dict
from neo4j import GraphDatabase


@dataclass
class NodeType:
    name: str
    properties: List[str]


@dataclass
class RelationType:
    name: str
    source: str
    target: str


class Neo4jClient:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def run_query(self, query, parameters=None):
        with self.driver.session() as session:
            result = session.run(query, parameters or {})
            return [record for record in result]  


class GraphSchema:
    def __init__(self):
        self.nodes: Dict[str, NodeType] = {}
        self.relations: List[RelationType] = []

    def add_node(self, name: str, properties: List[str]):
        self.nodes[name] = NodeType(name, properties)

    def add_relation(self, name: str, source: str, target: str):
        self.relations.append(RelationType(name, source, target))

    def get_valid_relations(self, source_type: str):
        return [r for r in self.relations if r.source == source_type]


# Initialize schema
def build_schema():
    schema = GraphSchema()

    schema.add_node("Vessel", ["name", "imo"])
    schema.add_node("Port", ["name", "location"])
    schema.add_node("Event", ["type", "date"])

    schema.add_relation("DOCKED_AT", "Vessel", "Port")
    schema.add_relation("INVOLVED_IN", "Vessel", "Event")
    schema.add_relation("OCCURRED_AT", "Event", "Port")

    return schema