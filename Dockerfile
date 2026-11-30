# The image Render runs (see render.yaml). It serves the FastAPI app on the port in the
# PORT environment variable, which Render sets (10000 unless changed in the dashboard).

FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

# Run as an ordinary user, not root.
RUN useradd --create-home --uid 1000 user
USER user
WORKDIR /home/user/app

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_NO_DEV=1 \
    PATH="/home/user/app/.venv/bin:$PATH"

# Dependencies first, so a code change does not reinstall them.
COPY --chown=user pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-install-project

COPY --chown=user src ./src
COPY --chown=user app ./app
COPY --chown=user results ./results
RUN uv sync --frozen --no-editable

ENV PORT=10000
EXPOSE 10000
# Shell form so ${PORT} is expanded; exec makes uvicorn the main process, so it receives
# the stop signal and shuts down cleanly.
CMD exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT}
