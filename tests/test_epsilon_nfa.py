from backend.automata.nfa import NFA, EPSILON


def create_epsilon_nfa():
    return NFA(
        states={"q0", "q1", "q2", "q3", "q4"},
        alphabet={"a"},
        transitions={
            ("q0", EPSILON): {"q1"},
            ("q1", EPSILON): {"q2"},
            ("q2", "a"): {"q3"},
            ("q3", EPSILON): {"q4"}
        },
        initial_state="q0",
        final_states={"q4"}
    )


def test_epsilon_validation():
    nfa = create_epsilon_nfa()

    assert nfa.validate()["valid"] is True


def test_epsilon_closure():
    nfa = create_epsilon_nfa()

    assert nfa.epsilon_closure({"q0"}) == {
        "q0", "q1", "q2"
    }

    assert nfa.epsilon_closure({"q3"}) == {
        "q3", "q4"
    }


def test_empty_closure():
    nfa = create_epsilon_nfa()

    assert nfa.epsilon_closure(set()) == set()


def test_epsilon_cycle():
    nfa = create_epsilon_nfa()

    nfa.transitions[("q2", EPSILON)] = {"q0"}

    assert nfa.epsilon_closure({"q0"}) == {
        "q0", "q1", "q2"
    }


def test_epsilon_accepts():
    nfa = create_epsilon_nfa()

    assert nfa.accepts("a")
    assert not nfa.accepts("")
    assert not nfa.accepts("aa")
    assert not nfa.accepts("b")


def test_accept_empty_word():
    nfa = NFA(
        states={"q0", "q1"},
        alphabet={"a"},
        transitions={
            ("q0", EPSILON): {"q1"}
        },
        initial_state="q0",
        final_states={"q1"}
    )

    assert nfa.accepts("")


def test_epsilon_simulation():
    nfa = create_epsilon_nfa()

    result = nfa.simulate("a")

    assert result["accepted"] is True

    assert result["path"] == [
        ["q0", "q1", "q2"],
        ["q3", "q4"]
    ]

    assert result["steps"][0]["move"] == ["q3"]

    assert result["last_states"] == ["q3", "q4"]