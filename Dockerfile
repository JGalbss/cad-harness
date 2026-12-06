FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

# Open CASCADE (OCP) links against libGL even when it renders nothing.
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ENV UV_PYTHON_DOWNLOADS=never

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked

COPY . .

# docker run --rm -v "$PWD/out:/app/out" cad-harness          -> build every part
# docker run --rm cad-harness pytest                          -> run the checks
ENTRYPOINT ["uv", "run", "--locked"]
CMD ["cad.py"]
