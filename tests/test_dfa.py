from backend.automata.dfa import DFA


def test_even_number_of_ones():
    automaton = DFA(
        states={"q0", "q1"},
        alphabet={"0", "1"},
        transitions={
            ("q0", "0"): "q0",
            ("q0", "1"): "q1",
            ("q1", "0"): "q1",
            ("q1", "1"): "q0"
        },
        initial_state="q0",
        final_states={"q0"}
    )

    assert automaton.accepts("101")
    assert automaton.accepts("11")
    assert automaton.accepts("")
    assert not automaton.accepts("111")
    assert not automaton.accepts("01")