from backend.automata.nfa import NFA

nfa = NFA(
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

dfa = nfa.determinize()

print("NFA states:", sorted(nfa.states))
print("DFA states:", sorted(dfa.states))

print("Initial state:", dfa.initial_state)
print("Final states:", sorted(dfa.final_states))
print("Complete:", dfa.is_complete())

print("\nDFA transitions:")

for (source, symbol), destination in sorted(
    dfa.transitions.items()
):
    print(f"{source} --{symbol}--> {destination}")

while True:
    word = input("\nEnter a word (or exit): ")

    if word == "exit":
        break

    print("NFA accepts:", nfa.accepts(word))
    print("DFA accepts:", dfa.accepts(word))