# schema.py

from dataclasses import dataclass
from typing import List, Dict


@dataclass
class NodeType:
    name: str
    properties: List[str]


@dataclass
class RelationType:
    name: str
    source: str
    target: str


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

    # Core
    schema.add_node("Ship", ["name", "imo", "mmsi", "type", "flag", "tonnage"])
    schema.add_node("Port", ["name"])
    schema.add_node("Country", ["name"])
    schema.add_node("Event", ["type", "timestamp"])
    schema.add_node("Weather", ["wind", "wave_height", "visibility"])
    schema.add_node("Route", ["name"])
    schema.add_node("Cargo", ["type"])
    schema.add_node("Schedule", ["eta", "etd"])
    schema.add_node("Sensor", ["type"])
    schema.add_node("Weapon", ["type"])

    # Relations
    schema.add_relation("REGISTERED_IN", "Ship", "Country")
    schema.add_relation("CURRENTLY_AT", "Ship", "Port")
    schema.add_relation("SAILING_TO", "Ship", "Port")
    schema.add_relation("PARTICIPATED_IN", "Ship", "Event")

    schema.add_relation("OCCURRED_AT", "Event", "Port")
    schema.add_relation("INVOLVES", "Event", "Ship")

    schema.add_relation("LOCATED_IN", "Port", "Country")
    schema.add_relation("TRAVELS_ALONG", "Ship", "Route")

    schema.add_relation("OBSERVED_AT", "Weather", "Port")
    schema.add_relation("EXPERIENCED", "Ship", "Weather")

    schema.add_relation("CARRIES", "Ship", "Cargo")
    schema.add_relation("HAS_SCHEDULE", "Ship", "Schedule")

    schema.add_relation("EQUIPPED_WITH", "Ship", "Sensor")
    schema.add_relation("ARMED_WITH", "Ship", "Weapon")

    return schema