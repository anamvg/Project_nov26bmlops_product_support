from rag.chunk_documents import chunk_document
from rag.load_documents import load_documents
from rag.retrieve_documents import retrieve_documents


def test_load_documents_returns_documents():
    documents = load_documents()

    assert len(documents) > 0

    for document in documents:
        assert "source" in document
        assert "content" in document
        assert document["content"].strip() != ""


def test_chunk_document_returns_valid_chunks():
    document = {
        "source": "example.md",
        "content": (
            "# Installation\n\n"
            "Install Nexus.\n\n"
            "## Requirements\n\n"
            "Python 3.12 is required."
        ),
    }

    chunks = chunk_document(document)

    assert len(chunks) > 0

    for chunk in chunks:
        assert chunk["source"] == "example.md"
        assert chunk["section"] != ""
        assert chunk["content"].strip() != ""


def test_retrieve_documents_returns_relevant_chunk():
    chunks = [
        {
            "source": "api_reference.md",
            "section": "Webhooks > Creating a webhook",
            "content": "Configure a webhook to receive task_completed events.",
        },
        {
            "source": "installation_guide_v3.md",
            "section": "Installation > Python",
            "content": "Install Nexus using pip install nexus.",
        },
    ]

    results = retrieve_documents(
        query="How do I configure a webhook for task_completed events?",
        chunks=chunks,
        top_k=2,
    )

    assert len(results) > 0
    assert results[0]["section"] == "Webhooks > Creating a webhook"
    assert results[0]["score"] > 0
