from openai import OpenAI
import json
import ollama

class LLMExtractor:
    def __init__(self, model="mistral:latest"):
        self.client = OpenAI(
            base_url="http://localhost:11434/v1",
            api_key="ollama"  # dummy value (required but ignored)
        )
        self.model = model

    def extract(self, text: str):
        prompt = f"""
You are an expert maritime information extraction system.

Extract structured graph data from the text.

STRICT RULES:
- Use ONLY these entity types:
  Ship, Port, Country, Event, Weather, Cargo, Route, Sensor, Weapon

- Use ONLY these relationships:
  REGISTERED_IN, CURRENTLY_AT, SAILING_TO, PARTICIPATED_IN,
  OCCURRED_AT, INVOLVES, CAUSED_BY,
  LOCATED_IN, TRAVELS_ALONG,
  OBSERVED_AT, EXPERIENCED,
  CARRIES, HAS_SCHEDULE,
  EQUIPPED_WITH, ARMED_WITH

Return JSON ONLY in this format:
{{
  "entities": [{{"type": "", "value": ""}}],
  "relations": [["Entity1", "RELATION", "Entity2"]]
}}

TEXT:
{text}
"""

        response = ollama.chat(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response["message"]["content"]



        try:
            return json.loads(content)
        except:
            return {"entities": [], "relations": []}