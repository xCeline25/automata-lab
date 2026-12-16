from backend.automata.nfa import NFA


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


def test_nfa_validation():
    nfa = create_nfa()

    assert nfa.validate()["valid"] is True


def test_nfa_move():
    nfa = create_nfa()

    assert nfa.move({"q0"}, "0") == {"q0", "q1"}

    assert nfa.move({"q0", "q1"}, "1") == {
        "q0", "q2"
    }


def test_nfa_accepts():
    nfa = create_nfa()

    assert nfa.accepts("01")
    assert nfa.accepts("1101")
    assert nfa.accepts("0001")
    assert nfa.accepts("0101")


def test_nfa_rejects():
    nfa = create_nfa()

    assert not nfa.accepts("")
    assert not nfa.accepts("10")
    assert not nfa.accepts("111")
    assert not nfa.accepts("010")
    assert not nfa.accepts("abc")


def test_nfa_simulation():
    nfa = create_nfa()

    result = nfa.simulate("01")

    assert result["accepted"] is True

    assert result["path"] == [
        ["q0"],
        ["q0", "q1"],
        ["q0", "q2"]
    ]

    assert result["last_states"] == ["q0", "q2"]
    assert result["error"] is None


def test_nfa_invalid_destination():
    nfa = create_nfa()

    nfa.transitions[("q0", "0")] = {"q5"}

    assert nfa.validate()["valid"] is False