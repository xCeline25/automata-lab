from backend.automata.dfa import DFA

automaton = DFA(
    states={"q0", "q1", "q2", "q3", "q4"},
    alphabet={"a", "b"},
    transitions={
        ("q0", "a"): "q1",
        ("q1", "a"): "q2",
        ("q3", "a"): "q4",
        ("q4", "a"): "q3"
    },
    initial_state="q0",
    final_states={"q2", "q4"}
)

print("Original states:", sorted(automaton.states))

print("Reachable states:",
      sorted(automaton.reachable_states()))

print("Unreachable states:",
      sorted(automaton.unreachable_states()))

reduced = automaton.remove_unreachable_states()

print("Reduced states:", sorted(reduced.states))
print("Final states:", sorted(reduced.final_states))