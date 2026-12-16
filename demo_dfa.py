from backend.automata.dfa import DFA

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

words = ["101", "11", "", "111", "01"]

for word in words:
    result = automaton.accepts(word)
    print(f"Word: {word!r} -> {'Accepted' if result else 'Rejected'}")