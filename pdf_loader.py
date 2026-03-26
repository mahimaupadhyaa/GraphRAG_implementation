# pdf_loader.py

from pypdf import PdfReader


class PDFLoader:
    def load(self, file_path: str):
        reader = PdfReader(file_path)
        text = []

        for page in reader.pages:
            content = page.extract_text()
            if content:
                text.append(content)

        return "\n".join(text)