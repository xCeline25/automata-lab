from itertools import product

import pytest

from backend.automata.thompson import (
    regex_to_nfa,
    Thompson
)


@pytest.mark.parametrize("regex, accepted, rejected", [

    ("a",
     ["a"],
     ["", "b", "aa"]),

    ("ab",
     ["ab"],
     ["", "a", "ba", "abb"]),

    ("a|b",
     ["a", "b"],
     ["", "ab", "aa"]),

    ("a*",
     ["", "a", "aa", "aaaa"],
     ["b", "ab"]),

    ("(a|b)*",
     ["", "a", "b", "abba"],
     ["c", "abc"]),

    ("(a|b)*abb",
     ["abb", "aabb", "bababb"],
     ["", "ab", "abba", "aba"]),

    ("ε",
     [""],
     ["a", "b"]),

    ("∅",
     [],
     ["", "a", "b"])

])
def test_regex_acceptance(regex, accepted, rejected):

    nfa = regex_to_nfa(regex)

    assert nfa.validate()["valid"]

    for word in accepted:
        assert nfa.accepts(word)

    for word in rejected:
        assert not nfa.accepts(word)


def test_determinization_and_minimization():

    nfa = regex_to_nfa("(a|b)*abb")

    dfa = nfa.determinize()
    minimal = dfa.minimize()

    assert minimal.is_complete()
    assert len(minimal.states) == 4

    for length in range(7):

        for symbols in product("ab", repeat=length):

            word = "".join(symbols)

            expected = word.endswith("abb")

            assert nfa.accepts(word) == expected
            assert dfa.accepts(word) == expected
            assert minimal.accepts(word) == expected


def test_builder_reuse():

    builder = Thompson()

    first = builder.build("a")
    second = builder.build("b")

    assert first.accepts("a")
    assert not first.accepts("b")

    assert second.accepts("b")
    assert not second.accepts("a")


def test_invalid_regex():

    with pytest.raises(ValueError):
        regex_to_nfa("a|")