
from pathlib import Path

from langchain.tools import tool


# Only this folder can be accessed
DOCUMENTS_DIR = (
    Path(__file__).resolve().parent / "documents"
).resolve()

# Safety limits
MAX_FILE_BYTES = 100_000
MAX_RETURN_CHARS = 12_000

ALLOWED_EXTENSIONS = {".txt", ".md"}


@tool
def read_local_file(filename: str) -> str:
    """
    Read a .txt or .md file from the approved documents folder.

    Use this when the user asks about local notes or files.
    Provide the filename, such as python_notes.txt.
    This tool cannot access files outside the documents folder.
    """

    try:
        # Allow filenames only, not folder paths
        if (
            not filename
            or filename in {".", ".."}
            or "/" in filename
            or "\\" in filename
            or ":" in filename
        ):
            return "Error: Provide a filename only."

        # Check file extension
        if Path(filename).suffix.lower() not in ALLOWED_EXTENSIONS:
            return "Error: Only .txt and .md files are supported."

        # Build the complete file path
        file_path = (DOCUMENTS_DIR / filename).resolve()

        # Check the file stays inside documents
        if file_path.parent != DOCUMENTS_DIR:
            return "Error: Access outside documents is forbidden."

        # Check that the file exists
        if not file_path.is_file():
            return f"Error: File '{filename}' not found."

        # Limit file size
        if file_path.stat().st_size > MAX_FILE_BYTES:
            return "Error: File exceeds the 100 KB limit."

        # Read only a limited amount of text
        with file_path.open(
            "r",
            encoding="utf-8"
        ) as file:
            content = file.read(MAX_RETURN_CHARS + 1)

        if not content.strip():
            return "This file is empty."

        if len(content) > MAX_RETURN_CHARS:
            content = (
                content[:MAX_RETURN_CHARS]
                + "\n[Content truncated]"
            )

        return f"File: {filename}\n\n{content}"

    except UnicodeDecodeError:
        return "Error: File must contain UTF-8 text."

    except OSError as error:
        return f"Error reading file: {error}"
