
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"


def load_documents():
    documents = []
    if not KNOWLEDGE_BASE_DIR.exists():
        raise FileNotFoundError(
            f"Knowledge base not found: {KNOWLEDGE_BASE_DIR}"
        )

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            print(f"Skipping empty file: {file_path.name}")
            continue

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents

if __name__ == "__main__":
    docs = load_documents()
    print(f"\nDocuments loaded: {len(docs)}")

    for doc in docs:
        print(f"- {doc['source']}")
    print("\nDocument loading completed!")
