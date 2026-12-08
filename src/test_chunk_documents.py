from rag.load_documents import load_documents
from rag.chunk_documents import chunk_webhook_section


# Load all source documents.
documents = load_documents()

# Select the API reference.
api_document = next(
    doc for doc in documents
    if doc["source"] == "api_reference.md"
)

# Split the webhook section into chunks.
chunks = chunk_webhook_section(api_document)

print(f"Number of chunks: {len(chunks)}")

for i, chunk in enumerate(chunks, start=1):
    print(f"\nCHUNK {i}")
    print(f"Source: {chunk['source']}")
    print(f"Section: {chunk['section']}")
    print(f"Content:\n{chunk['content']}")
