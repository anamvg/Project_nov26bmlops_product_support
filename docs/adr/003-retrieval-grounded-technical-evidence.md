# ADR 003: Use Document Retrieval to Ground Technical Recommendations

- **Status:** Accepted
- **Date:** 2026-12-14

## Context

The Nexus AI Support Assistant must help support agents investigate technical problems using available product documentation.

Relevant sources include:

- API references.
- Installation guides.
- Common errors and troubleshooting FAQs.
- Product release notes.
- Known-issue records.

Generating recommendations using only an LLM's internal knowledge would make it difficult to verify whether the information reflects the actual Nexus Platform documentation.

The system therefore needs a retrieval mechanism that identifies relevant technical evidence and makes its sources available for human verification.

## Decision

We will use a Retrieval-Augmented Generation (RAG) approach to provide technical evidence for support investigations.

The retrieval pipeline will:

1. Load available technical documents.
2. Split documents into manageable chunks while preserving section information.
3. Retrieve relevant chunks based on the support ticket or investigation query.
4. Provide retrieved evidence to the recommendation-generation stage.
5. Preserve source references so support agents can verify the information.

For the MVP, retrieval will use keyword-overlap scoring.

The current implementation removes common stop words, compares query keywords with document chunk keywords, ranks chunks by the number of shared keywords and returns the highest-scoring results.

An LLM may use retrieved passages to prepare internal recommendations, but it must not invent technical instructions or present unsupported claims as documented facts.

## Alternatives Considered

### LLM-only generation

We considered allowing the LLM to generate technical recommendations without retrieving product documentation.

We rejected this approach because the system needs traceable evidence grounded in the available Nexus Platform documentation.

### Keyword-based document retrieval

We selected keyword-based retrieval for the MVP because it is relatively simple, transparent and easy to test.

Its scores and matching keywords can be inspected, which helps explain why a particular document chunk was retrieved.

### Semantic or embedding-based retrieval

Embedding-based retrieval could identify passages with similar meanings even when they use different words.

We did not select it for the initial MVP because the current implementation can establish a simpler baseline without introducing additional infrastructure and complexity.

It may be evaluated as a future improvement if keyword retrieval proves insufficient.

## Consequences

### Positive consequences

- Recommendations can be grounded in available technical documentation.
- Retrieved passages can be inspected and checked by support agents.
- Retrieval behaviour is relatively transparent.
- The retrieval component can be tested independently.
- The architecture can later accommodate alternative retrieval methods.

### Trade-offs and limitations

- Keyword matching may miss relevant passages when terminology differs.
- Keyword-overlap scores do not represent semantic similarity or calibrated confidence.
- Document chunking can affect retrieval quality.
- Retrieval quality depends on document coverage, structure and freshness.
- Retrieved evidence does not automatically guarantee that a generated recommendation is correct.

## Implementation Notes

The current implementation is located in:

- `src/rag/load_documents.py`
- `src/rag/chunk_documents.py`
- `src/rag/retrieve_documents.py`
- `tests/test_rag.py`

The retrieval implementation uses keyword overlap and does not currently use embeddings or a vector database.

Retrieved document chunks must retain their source information so that recommendations can be checked against the original documentation.

Retrieval quality must be evaluated as part of the complete investigation workflow.
