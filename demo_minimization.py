from backend.automata.dfa import DFA

dfa = DFA(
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

minimized = dfa.minimize()

print("Before minimization:")
print("States:", sorted(dfa.states))
print("Number of states:", len(dfa.states))

print("\nAfter minimization:")
print("States:", sorted(minimized.states))
print("Number of states:", len(minimized.states))
print("Initial state:", minimized.initial_state)
print("Final states:", sorted(minimized.final_states))

reduction = (
    1 - len(minimized.states) / len(dfa.states)
) * 100

print(f"Reduction: {reduction:.2f}%")

print("\nMinimized transitions:")

for (source, symbol), destination in sorted(
    minimized.transitions.items()
):
    print(f"{source} --{symbol}--> {destination}")

while True:
    word = input("\nEnter a word (or exit): ")

    if word == "exit":
        break

    print("Original DFA:", dfa.accepts(word))
    print("Minimized DFA:", minimized.accepts(word))