# utils/schema_mapper.py

class SchemaMapper:

    ENTITY_MAP = {
        "ship": "Ship",
        "vessel": "Ship",
        "boat": "Ship",
        "harbor": "Port",
        "port": "Port"
    }

    def normalize_entity(self, entity_type: str):
        return self.ENTITY_MAP.get(entity_type.lower(), entity_type)

    def normalize_entities(self, entities):
        for e in entities:
            e["type"] = self.normalize_entity(e["type"])
        return entities