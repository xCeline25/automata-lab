from itertools import product

from backend.automata.dfa import DFA


def create_non_minimal_dfa():
    return DFA(
        states={"q0", "q1", "q2", "q3"},
        alphabet={"0", "1"},
        transitions={
            ("q0", "0"): "q2",
            ("q0", "1"): "q1",

            ("q1", "0"): "q0",
            ("q1", "1"): "q1",

            ("q2", "0"): "q2",
            ("q2", "1"): "q3",

            ("q3", "0"): "q0",
            ("q3", "1"): "q1"
        },
        initial_state="q0",
        final_states={"q1", "q3"}
    )


def test_minimization():
    dfa = create_non_minimal_dfa()

    minimized = dfa.minimize()

    assert len(minimized.states) == 2
    assert len(minimized.transitions) == 4
    assert minimized.is_complete()
    assert minimized.validate()["valid"] is True


def test_language_preservation():
    dfa = create_non_minimal_dfa()
    minimized = dfa.minimize()

    for length in range(7):
        for symbols in product("01", repeat=length):

            word = "".join(symbols)

            assert dfa.accepts(word) == minimized.accepts(word)


def test_original_unchanged():
    dfa = create_non_minimal_dfa()

    dfa.minimize()

    assert len(dfa.states) == 4
    assert len(dfa.transitions) == 8


def test_already_minimal():
    dfa = create_non_minimal_dfa().minimize()

    minimized = dfa.minimize()

    assert len(minimized.states) == len(dfa.states)


def test_unreachable_states():
    dfa = create_non_minimal_dfa()

    dfa.states.add("q4")
    dfa.transitions[("q4", "0")] = "q4"
    dfa.transitions[("q4", "1")] = "q4"

    minimized = dfa.minimize()

    assert len(minimized.states) == 2


def test_incomplete_dfa():
    dfa = DFA(
        states={"q0", "q1"},
        alphabet={"a", "b"},
        transitions={
            ("q0", "a"): "q1",
            ("q1", "a"): "q1"
        },
        initial_state="q0",
        final_states={"q1"}
    )

    minimized = dfa.minimize()

    assert minimized.is_complete()
    assert len(minimized.states) == 3

    assert minimized.accepts("aaa")
    assert not minimized.accepts("ab")


def test_empty_language():
    dfa = create_non_minimal_dfa()
    dfa.final_states = set()

    minimized = dfa.minimize()

    assert len(minimized.states) == 1
    assert not minimized.accepts("")
    assert not minimized.accepts("101")


def test_universal_language():
    dfa = create_non_minimal_dfa()
    dfa.final_states = dfa.states.copy()

    minimized = dfa.minimize()

    assert len(minimized.states) == 1
    assert minimized.accepts("")
    assert minimized.accepts("101")


def test_distinguishable_states():
    dfa = DFA(
        states={"q0", "q1", "q2"},
        alphabet={"a", "b"},
        transitions={
            ("q0", "a"): "q1",
            ("q0", "b"): "q0",
            ("q1", "a"): "q2",
            ("q1", "b"): "q1",
            ("q2", "a"): "q2",
            ("q2", "b"): "q2"
        },
        initial_state="q0",
        final_states={"q2"}
    )

    minimized = dfa.minimize()

    assert len(minimized.states) == 3