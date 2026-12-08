from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS_DIR = PROJECT_ROOT / "data" / "source_documents"


def load_documents() -> list[dict]:
    """
    Load all Markdown documents from the source_documents directory.
    """

    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "content": content,
        })

    return documents
