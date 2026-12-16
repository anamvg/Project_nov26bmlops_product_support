# ADR 005 — API Framework Selection

**Problem:** The investigation workflow needs an API that returns schema-validated results and supports request IDs, input validation, and server-side configuration.

**Options:**
1. FastAPI with Pydantic.
2. Flask with a separate validation library.

**Choice:** Use FastAPI with Pydantic.

**Evidence:** The project is already implemented in Python. FastAPI integrates with Pydantic for request and response validation and automatically generates API documentation. This reduces the additional implementation work required before the December 16 deadline.
