from backend.automata.dfa import DFA

a = DFA(
    states={"A0", "A1"},
    alphabet={"0", "1"},
    transitions={
        ("A0", "0"): "A0",
        ("A0", "1"): "A1",
        ("A1", "0"): "A1",
        ("A1", "1"): "A0"
    },
    initial_state="A0",
    final_states={"A0"}
)

b = DFA(
    states={"B0", "B1"},
    alphabet={"0", "1"},
    transitions={
        ("B0", "0"): "B0",
        ("B0", "1"): "B1",
        ("B1", "0"): "B0",
        ("B1", "1"): "B1"
    },
    initial_state="B0",
    final_states={"B1"}
)

operations = {
    "Complement": a.complement(),
    "Union": a.union(b),
    "Intersection": a.intersection(b),
    "Difference": a.difference(b),
    "Symmetric difference": a.symmetric_difference(b)
}

print("AutomataLab - Language Operations")

while True:

    word = input("\nEnter a word (or exit): ")

    if word == "exit":
        break

    if any(symbol not in a.alphabet for symbol in word):
        print("Invalid word")
        continue

    print("\nAutomaton A:", a.accepts(word))
    print("Automaton B:", b.accepts(word))

    for name, automaton in operations.items():
        print(f"{name}: {automaton.accepts(word)}")