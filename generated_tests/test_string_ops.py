import pytest

from src.string_ops import String_Ops


@pytest.fixture
def string_ops():
    return String_Ops()


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello", "olleh"),
        ("", ""),
        ("a", "a"),
        ("racecar", "racecar"),
        ("  hello  ", "  olleh  "),
        ("12345", "54321"),
        ("こんにちは", "はちにんこ"),
        ("🙂🙃", "🙃🙂"),
    ],
)
def test_reverse_string(string_ops, text, expected):
    assert string_ops.reverse_string(text) == expected


@pytest.mark.parametrize("text", [None, 123, 1.5])
def test_reverse_string_raises_type_error_for_non_sliceable_input(string_ops, text):
    with pytest.raises(TypeError):
        string_ops.reverse_string(text)