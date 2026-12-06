# CAD project

Parts are Python code. build123d builds them on the Open CASCADE kernel. Units are millimetres.

## Layout

- `parts/<name>.py` defines `build(**params) -> Part`. Every parameter has a default.
- `cad.py` builds parts, checks them, prints measurements as JSON, and writes STEP and STL files to `out/`.
- `tests/` holds pytest checks. `test_parts.py` already checks that every part is a sound solid.

## Commands

- `uv run cad.py` builds every part. `uv run cad.py <name>` builds one part.
- `uv run pytest` runs the checks.
- `docker build -t cad-harness . && docker run --rm cad-harness pytest` runs the same checks on Linux.

## Rules

1. After every change, run `uv run cad.py <name>` and read the JSON. A part is done when `sound` is true and the numbers match the intent.
2. After each boolean (`+`, `-`, `&`), confirm the volume changed in the expected direction. Open CASCADE can drop an operation without an error.
3. Select edges and faces by geometry (`filter_by`, `sort_by`, `group_by`). Never select by list index, because indexes change when the model changes.
4. Write a test in `tests/` for each fact a part must keep, such as a clearance, a hole size, or a fit.
5. To check interference between two parts, assert that `(a & b).volume` is 0.
6. Upgrade `build123d` and `build123d-mcp` together. The MCP server must use the same build123d version as the project.

## build123d MCP server

`.mcp.json` starts build123d-mcp in this project's environment. Use it to try geometry, render previews, and measure. When the geometry works, move it into `parts/` and add a test.

## Skills

`.claude/skills/` holds skills for modelling (`b123d-modeling`, `b123d-edit`, `b123d-repair`) and engineering (`quick-fea`, `thermal-fluids-calc`, `machine-element-sizing`). Run the FEA and thermal scripts with `uv run --group analysis python <script>`.

## API notes

Add one line here each time a build123d call surprises you: a wrong name, a wrong argument order, or an odd result.

- `Shape.is_valid` is a property in 0.13, not a method.
- `Compound.split(plane)` returns a list. Wrap it in `Compound(...)` before projecting.
- `project_to_viewport` can segfault on an exact top view of a lofted solid. Tilt the viewpoint slightly.
- A smooth `loft` through a few uneven sections can bulge between them. Loft through dense, evenly spaced sections from a smooth fit (for example PCHIP).
