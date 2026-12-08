from rag.load_documents import load_documents
from rag.chunk_documents import chunk_document


# Load all source documents.
documents = load_documents()

all_chunks = []

# Process each document.
for document in documents:
    chunks = chunk_document(document)
    all_chunks.extend(chunks)

    print(f"\nDOCUMENT: {document['source']}")
    print(f"Number of chunks: {len(chunks)}")

# Display a summary.
print("\nTOTAL CHUNKS:", len(all_chunks))

# Display the first five chunks.
for i, chunk in enumerate(all_chunks[:5], start=1):
    print(f"\nCHUNK {i}")
    print("Source:", chunk["source"])
    print("Section:", chunk["section"])
    print("Content preview:", chunk["content"][:250])
