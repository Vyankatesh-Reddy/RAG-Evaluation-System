from pathlib import Path
from langchain_core.documents import Document

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_text_document(file_path: Path) -> Document:
    """Load a text file and convert it into a LangChain Document."""

    if not file_path.exists():
        raise FileNotFoundError(f"Document not found: {file_path}")

    text = file_path.read_text(encoding="utf-8")

    document = Document(
        page_content=text,
        metadata={
            "source": str(file_path),
            "file_type": "txt",
        },
    )

    return document


if __name__ == "__main__":
    file_path = PROJECT_ROOT / "data" / "company_policy.txt"
    document = load_text_document(file_path)

    print("===== DOCUMENT LOADED =====")
    print("Source:", document.metadata["source"])
    print("Content length:", len(document.page_content))
    print("\nDocument content:\n")
    print(document.page_content)
