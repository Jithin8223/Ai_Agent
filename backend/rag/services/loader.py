from pathlib import Path

from pypdf import PdfReader
from docx import Document


class DocumentLoader:

    @staticmethod
    def load(file_path: str) -> str:
        """
        Load text from PDF, DOCX, or TXT.
        """

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return DocumentLoader.load_pdf(file_path)

        elif extension == ".docx":
            return DocumentLoader.load_docx(file_path)

        elif extension == ".txt":
            return DocumentLoader.load_txt(file_path)

        raise Exception(f"Unsupported file type: {extension}")

    @staticmethod
    def load_pdf(file_path: str) -> str:
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text.strip()

    @staticmethod
    def load_docx(file_path: str) -> str:
        document = Document(file_path)

        paragraphs = []

        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                paragraphs.append(paragraph.text)

        return "\n".join(paragraphs)

    @staticmethod
    def load_txt(file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()