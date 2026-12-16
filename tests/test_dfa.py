from backend.automata.dfa import DFA


def test_dfa_simulation():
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

    result = automaton.simulate("101")

    assert result["accepted"] is True

    assert result["path"] == [
        "q0", "q1", "q1", "q0"
    ]

    assert len(result["steps"]) == 3
    assert result["last_state"] == "q0"
    assert result["error"] is None


def test_valid_dfa():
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

    result = automaton.validate()

    assert result["valid"] is True
    assert result["errors"] == []    

def test_invalid_dfa():
    automaton = DFA(
        states={"q0", "q1"},
        alphabet={"0", "1"},
        transitions={
            ("q0", "0"): "q5"
        },
        initial_state="q3",
        final_states={"q8"}
    )

    result = automaton.validate()

    assert result["valid"] is False
    assert len(result["errors"]) == 3   