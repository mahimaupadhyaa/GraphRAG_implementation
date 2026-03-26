# context_builder.py (UPGRADED)

class ContextBuilder:

    def build(self, paths):
        sentences = []

        for p in paths:
            n = p.get("n", {})
            m = p.get("m", {})
            r = p.get("relation", "")

            sentence = f"{n.get('name')} {r.replace('_', ' ').lower()} {m.get('name')}"
            sentences.append(sentence)

        return "\n".join(sentences)