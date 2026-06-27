from pathlib import Path

from .base import BaseTool


class FileReaderTool(BaseTool):

    name = "file_reader"

    description = "Read text files."

    def run(self, path):

        path = Path(path)

        if not path.exists():
            return {
                "success": False,
                "error": "File not found.",
            }

        return {
            "success": True,
            "content": path.read_text(
                encoding="utf-8",
                errors="ignore",
            ),
        }