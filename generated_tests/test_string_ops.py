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
        ("ab", "ba"),
        ("  spaced text  ", "  txet decaps  "),
        ("12345", "54321"),
        ("Hello, world!", "!dlrow ,olleH"),
        ("こんにちは", "はちにんこ"),
        ("e\u0301", "\u0301e"),
    ],
)
def test_reverse_string(string_ops, text, expected):
    assert string_ops.reverse_string(text) == expected


def test_reverse_string_does_not_modify_input(string_ops):
    text = "immutable"

    string_ops.reverse_string(text)

    assert text == "immutable"


@pytest.mark.parametrize("text", [None, 123, 1.5, object()])
def test_reverse_string_raises_type_error_for_non_sliceable_input(string_ops, text):
    with pytest.raises(TypeError):
        string_ops.reverse_string(text)