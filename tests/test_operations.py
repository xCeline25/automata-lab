from itertools import product

import pytest

from backend.automata.dfa import DFA


def create_automaton_a():
    return DFA(
        states={"A0", "A1"},
        alphabet={"0", "1"},
        transitions={
            ("A0", "0"): "A0",
            ("A0", "1"): "A1",
            ("A1", "0"): "A1",
            ("A1", "1"): "A0"
        },
        initial_state="A0",
        final_states={"A0"}
    )


def create_automaton_b():
    return DFA(
        states={"B0", "B1"},
        alphabet={"0", "1"},
        transitions={
            ("B0", "0"): "B0",
            ("B0", "1"): "B1",
            ("B1", "0"): "B0",
            ("B1", "1"): "B1"
        },
        initial_state="B0",
        final_states={"B1"}
    )


def generate_words():
    for length in range(7):
        for symbols in product("01", repeat=length):
            yield "".join(symbols)


def test_complement():
    a = create_automaton_a()
    result = a.complement()

    for word in generate_words():
        assert result.accepts(word) == (
            not a.accepts(word)
        )


def test_union():
    a = create_automaton_a()
    b = create_automaton_b()

    result = a.union(b)

    for word in generate_words():
        assert result.accepts(word) == (
            a.accepts(word) or b.accepts(word)
        )


def test_intersection():
    a = create_automaton_a()
    b = create_automaton_b()

    result = a.intersection(b)

    for word in generate_words():
        assert result.accepts(word) == (
            a.accepts(word) and b.accepts(word)
        )


def test_difference():
    a = create_automaton_a()
    b = create_automaton_b()

    result = a.difference(b)

    for word in generate_words():
        assert result.accepts(word) == (
            a.accepts(word) and not b.accepts(word)
        )


def test_symmetric_difference():
    a = create_automaton_a()
    b = create_automaton_b()

    result = a.symmetric_difference(b)

    for word in generate_words():
        assert result.accepts(word) == (
            a.accepts(word) != b.accepts(word)
        )


def test_product_structure():
    a = create_automaton_a()
    b = create_automaton_b()

    result = a.intersection(b)

    assert result.validate()["valid"]
    assert result.is_complete()
    assert len(result.states) == 4


def test_different_alphabets():
    a = create_automaton_a()

    b = DFA(
        states={"q0"},
        alphabet={"a"},
        transitions={
            ("q0", "a"): "q0"
        },
        initial_state="q0",
        final_states={"q0"}
    )

    with pytest.raises(ValueError):
        a.union(b)


def test_complement_incomplete():
    a = DFA(
        states={"q0"},
        alphabet={"a", "b"},
        transitions={
            ("q0", "a"): "q0"
        },
        initial_state="q0",
        final_states={"q0"}
    )

    result = a.complement()

    assert result.is_complete()
    assert result.accepts("b")
    assert result.accepts("ab")
    assert not result.accepts("aaa")
    assert not result.accepts("")