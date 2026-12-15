# Use a slim Python 3.12 image
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Set environment variables for uv
ENV UV_PROJECT_ENVIRONMENT=/app/.venv
ENV PATH="/app/.venv/bin:$PATH"

# Copy dependency files first (for better layer caching)
COPY pyproject.toml uv.lock ./

# Install dependencies (without dev dependencies)
RUN uv sync --locked --no-dev

# Copy the rest of the project
COPY . .

# Set the entrypoint to the investigate_ticket script
ENTRYPOINT ["uv", "run", "python", "src/investigate_ticket.py"]
CMD ["TK-001"]
