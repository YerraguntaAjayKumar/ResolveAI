from pathlib import Path
from rag_service.vector_store import add_document


def main():
    for path in sorted(Path("knowledge_base").iterdir()):
        if path.suffix.lower() in {".txt", ".pdf"}:
            count = add_document(
                path.name,
                path.read_bytes()
            )
            print(f"Indexed {path.name}: {count} chunks")


if __name__ == "__main__":
    main()
