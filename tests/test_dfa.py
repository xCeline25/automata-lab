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

def create_dfa_with_unreachable_states():
    return DFA(
        states={"q0", "q1", "q2", "q3", "q4"},
        alphabet={"a", "b"},
        transitions={
            ("q0", "a"): "q1",
            ("q0", "b"): "q0",

            ("q1", "a"): "q2",
            ("q1", "b"): "q1",

            ("q2", "a"): "q0",
            ("q2", "b"): "q2",

            ("q3", "a"): "q4",
            ("q3", "b"): "q4",

            ("q4", "a"): "q3",
            ("q4", "b"): "q3"
        },
        initial_state="q0",
        final_states={"q2", "q4"}
    )


def test_reachable_states():
    automaton = create_dfa_with_unreachable_states()

    assert automaton.reachable_states() == {
        "q0", "q1", "q2"
    }


def test_unreachable_states():
    automaton = create_dfa_with_unreachable_states()

    assert automaton.unreachable_states() == {
        "q3", "q4"
    }


def test_remove_unreachable_states():
    automaton = create_dfa_with_unreachable_states()

    reduced = automaton.remove_unreachable_states()

    assert reduced.states == {"q0", "q1", "q2"}
    assert reduced.final_states == {"q2"}
    assert len(reduced.transitions) == 6
    assert reduced.validate()["valid"] is True

    # Verify that the original DFA is unchanged
    assert len(automaton.states) == 5

    # Verify language preservation on sample words
    for word in ["", "a", "aa", "aaa", "aab", "bbb"]:
        assert automaton.accepts(word) == reduced.accepts(word)    


def create_incomplete_dfa():
    return DFA(
        states={"q0", "q1"},
        alphabet={"a", "b"},
        transitions={
            ("q0", "a"): "q1",
            ("q1", "a"): "q1"
        },
        initial_state="q0",
        final_states={"q1"}
    )


def test_is_complete():
    automaton = create_incomplete_dfa()

    assert automaton.is_complete() is False


def test_missing_transitions():
    automaton = create_incomplete_dfa()

    assert set(automaton.missing_transitions()) == {
        ("q0", "b"),
        ("q1", "b")
    }


def test_complete_dfa():
    automaton = create_incomplete_dfa()

    completed = automaton.complete()

    assert completed.is_complete() is True
    assert completed.validate()["valid"] is True

    assert len(completed.states) == 3
    assert len(completed.transitions) == 6

    assert "sink" in completed.states
    assert "sink" not in completed.final_states

    # Original automaton remains unchanged
    assert automaton.is_complete() is False


def test_language_preservation():
    automaton = create_incomplete_dfa()
    completed = automaton.complete()

    words = ["", "a", "aa", "b", "ab", "ba", "aaa"]

    for word in words:
        assert automaton.accepts(word) == completed.accepts(word)


def test_already_complete():
    automaton = create_incomplete_dfa().complete()
    completed = automaton.complete()

    assert completed.states == automaton.states
    assert completed.transitions == automaton.transitions        