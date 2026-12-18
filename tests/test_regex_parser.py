import pytest

from backend.automata.regex_parser import (
    add_concatenation,
    to_postfix
)


def test_concatenation():
    assert add_concatenation("ab") == "a·b"


def test_complex_concatenation():
    assert (
        add_concatenation("(a|b)*abb")
        == "(a|b)*·a·b·b"
    )


@pytest.mark.parametrize("regex, expected", [
    ("a", "a"),
    ("ab", "ab·"),
    ("a|b", "ab|"),
    ("a*", "a*"),
    ("a(b|c)", "abc|·"),
    ("(a|b)*abb", "ab|*a·b·b·"),
    ("a|bc*", "abc*·|"),
    ("ε", "ε"),
    ("∅", "∅")
])
def test_postfix(regex, expected):
    assert to_postfix(regex) == expected


@pytest.mark.parametrize("regex", [
    "",
    "a|",
    "*a",
    "(ab",
    "ab)",
    "a||b",
    "()",
    "a@b"
])
def test_invalid_regex(regex):
    with pytest.raises(ValueError):
        to_postfix(regex)