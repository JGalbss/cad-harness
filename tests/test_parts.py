import pytest

from cad import is_sound, load_part, part_names
from parts import example_bracket


@pytest.mark.parametrize("name", part_names())
def test_part_is_sound(name: str) -> None:
    assert is_sound(load_part(name))


def test_bracket_holes_cut_material() -> None:
    # Open CASCADE can drop a subtraction silently, so check that bigger holes remove more volume.
    assert example_bracket.build(hole_diameter=6).volume < example_bracket.build(hole_diameter=4).volume
