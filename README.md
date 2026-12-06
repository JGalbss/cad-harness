# cad-harness

A template repo for code-first CAD with [build123d](https://github.com/gumyr/build123d) and Claude Code. Each part is a Python file. One command builds, checks, measures, and exports every part, on your laptop or in Docker.

## Start a project

```bash
gh repo create my-project --template JGalbss/cad-harness --private --clone
cd my-project
uv sync
uv run cad.py
```

`uv run cad.py` prints measurements as JSON and writes `out/<part>.step` and `out/<part>.stl`.

## Layout

| Path | Purpose |
| --- | --- |
| `parts/` | One file per part. Each file defines `build(**params) -> Part`. |
| `cad.py` | Builds parts, checks that each one is a valid solid, prints measurements, exports files. |
| `tests/` | pytest checks: every part is sound, plus facts about each part. |
| `CLAUDE.md` | Workflow rules and API notes for Claude Code. |
| `.mcp.json` | Starts [build123d-mcp](https://github.com/pzfreo/build123d-mcp) so Claude can preview and measure geometry. |
| `Dockerfile` | The same build and checks on Linux, for CI or a cloud worker. |

## Commands

| Command | Result |
| --- | --- |
| `uv run cad.py` | Build every part. Exit code 1 if any part is not sound. |
| `uv run cad.py <name>` | Build one part. |
| `uv run pytest` | Run the checks. |
| `docker build -t cad-harness .` | Build the Linux image. |
| `docker run --rm -v "$PWD/out:/app/out" cad-harness` | Build every part in Docker. |
| `docker run --rm cad-harness pytest` | Run the checks in Docker. |

GitHub Actions runs the Docker build and checks on every push.

## Add a part

1. Copy `parts/example_bracket.py` to `parts/<name>.py`.
2. Change `build()`. Give every parameter a default.
3. Run `uv run cad.py <name>`.
4. Add a test in `tests/` for each dimension or fit that must hold.

## Versions

build123d is pinned to `0.13.0` because build123d-mcp `0.3.91` does not support 0.14 yet. Upgrade the two together.

## View models

Open `out/*.step` in any CAD viewer, such as FreeCAD. Open `out/*.stl` in a slicer.
