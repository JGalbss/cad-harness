"""L-bracket with a filleted inside corner and two mounting holes. Replace or delete this example."""

from build123d import Align, Axis, Box, Cylinder, Part, Pos, fillet

ON_FLOOR = (Align.MIN, Align.CENTER, Align.MIN)
CENTERED_ON_FLOOR = (Align.CENTER, Align.CENTER, Align.MIN)


def build(
    width: float = 40,
    leg: float = 30,
    thickness: float = 5,
    hole_diameter: float = 5,
    corner_radius: float = 4,
) -> Part:
    bracket = Box(leg, width, thickness, align=ON_FLOOR) + Box(thickness, width, leg, align=ON_FLOOR)

    # Select the inside corner by position, never by index: it is the Y-parallel edge at x = z = thickness.
    inside_corner = (
        bracket.edges()
        .filter_by(Axis.Y)
        .filter_by(lambda edge: abs(edge.center().X - thickness) < 1e-6 and abs(edge.center().Z - thickness) < 1e-6)
    )
    bracket = fillet(inside_corner, corner_radius)

    hole = Cylinder(hole_diameter / 2, thickness, align=CENTERED_ON_FLOOR)
    hole_x = (thickness + corner_radius + leg) / 2
    return bracket - Pos(hole_x, -width / 4, 0) * hole - Pos(hole_x, width / 4, 0) * hole
