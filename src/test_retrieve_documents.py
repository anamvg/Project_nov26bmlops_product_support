
from data.prepare_ticket import prepare_ticket
from rag.chunk_documents import chunk_document
from rag.load_documents import load_documents
from rag.retrieve_documents import retrieve_documents

# Step 1: Load the source documents.
documents = load_documents()

# Step 2: Split documents into chunks.
all_chunks = []

for document in documents:
    chunks = chunk_document(document)
    all_chunks.extend(chunks)

# Get the ticket information.
prepared_ticket = prepare_ticket("TK-004")

# Use the ticket description as the retrieval query.
query = prepared_ticket["ticket"]["description"]
# Step 3: Define a test question.
#query = "How do I configure a webhook for task_completed events?"

# Step 4: Retrieve the most relevant chunks.
results = retrieve_documents(
    query=query,
    chunks=all_chunks,
    top_k=5,
)

# Step 5: Display the results.
print("QUERY:")
print(query)

print("\nTOTAL CHUNKS:", len(all_chunks))
print("RETRIEVED CHUNKS:", len(results))

for i, result in enumerate(results, start=1):

    print(f"\nRESULT {i}")
    print("Score:", result["score"])
    print("Matching keywords:", result["matching_keywords"])
    print("Source:", result["source"])
    print("Section:", result["section"])
    print("Content:")
    print(result["content"][:500])
