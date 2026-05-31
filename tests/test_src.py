import sys

sys.path.insert(0, ".")

import pytest
from cleangpt.src import collapse_extra_spaces


@pytest.mark.parametrize(
    "input_text, expected_text, expected_count",
    [
        ("hello world", "hello world", 0),
        ("hello    world", "hello world", 3),
        ("     hello", " hello", 4),
        ("a  b   c", "a b c", 3),
        ("", "", 0),
        ("   hello    ", " hello ", 5),
        ("hello   ", "hello ", 2),
    ],
)
def test_multiple_spaces(input_text, expected_text, expected_count):
    text, count = collapse_extra_spaces(input_text)
    assert text == expected_text
    assert count == expected_count
