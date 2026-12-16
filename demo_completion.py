from backend.automata.dfa import DFA

automaton = DFA(
    states={"q0", "q1"},
    alphabet={"a", "b"},
    transitions={
        ("q0", "a"): "q1",
        ("q1", "a"): "q1"
    },
    initial_state="q0",
    final_states={"q1"}
)

print("Before completion:")
print("Complete:", automaton.is_complete())
print("Missing transitions:", automaton.missing_transitions())

completed = automaton.complete()

print("\nAfter completion:")
print("Complete:", completed.is_complete())
print("States:", sorted(completed.states))

print("\nTransition table:")

for (source, symbol), destination in sorted(
    completed.transitions.items()
):
    print(f"{source} --{symbol}--> {destination}")