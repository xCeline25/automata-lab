from itertools import product

from backend.automata.nfa import NFA, EPSILON
from backend.automata.dfa import DFA


def create_nfa():
    return NFA(
        states={"q0", "q1", "q2"},
        alphabet={"0", "1"},
        transitions={
            ("q0", "0"): {"q0", "q1"},
            ("q0", "1"): {"q0"},
            ("q1", "1"): {"q2"}
        },
        initial_state="q0",
        final_states={"q2"}
    )


def test_determinization():
    nfa = create_nfa()
    dfa = nfa.determinize()

    assert isinstance(dfa, DFA)
    assert dfa.validate()["valid"] is True
    assert dfa.is_complete() is True
    assert len(dfa.states) == 3


def test_determinized_acceptance():
    dfa = create_nfa().determinize()

    assert dfa.accepts("01")
    assert dfa.accepts("1101")
    assert not dfa.accepts("10")
    assert not dfa.accepts("")


def test_language_preservation():
    nfa = create_nfa()
    dfa = nfa.determinize()

    for length in range(7):
        for symbols in product("01", repeat=length):

            word = "".join(symbols)

            assert nfa.accepts(word) == dfa.accepts(word)


def test_epsilon_determinization():
    nfa = NFA(
        states={"q0", "q1", "q2"},
        alphabet={"a"},
        transitions={
            ("q0", EPSILON): {"q1"},
            ("q1", "a"): {"q2"}
        },
        initial_state="q0",
        final_states={"q2"}
    )

    dfa = nfa.determinize()

    assert dfa.is_complete()
    assert dfa.accepts("a")
    assert not dfa.accepts("")
    assert not dfa.accepts("aa")

    for source, symbol in dfa.transitions:
        assert symbol != EPSILON


def test_empty_word_determinization():
    nfa = NFA(
        states={"q0", "q1"},
        alphabet={"a"},
        transitions={
            ("q0", EPSILON): {"q1"}
        },
        initial_state="q0",
        final_states={"q1"}
    )

    dfa = nfa.determinize()

    assert dfa.accepts("")
    assert dfa.initial_state in dfa.final_states


def test_sink_state():
    nfa = NFA(
        states={"q0", "q1"},
        alphabet={"a"},
        transitions={
            ("q0", "a"): {"q1"}
        },
        initial_state="q0",
        final_states={"q1"}
    )

    dfa = nfa.determinize()

    assert len(dfa.states) == 3
    assert dfa.is_complete()

    sink = dfa.transitions[("D1", "a")]

    assert dfa.transitions[(sink, "a")] == sink
    assert sink not in dfa.final_states