from rag.load_documents import load_documents


documents = load_documents()

print(f"Number of documents loaded: {len(documents)}")

for document in documents:
    print(
        f"{document['source']}: "
        f"{len(document['content'])} characters"
    )
