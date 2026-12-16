from backend.automata.nfa import NFA, EPSILON
import json

automaton = NFA(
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

print("Epsilon NFA Simulator")

print(
    "Initial epsilon closure:",
    sorted(automaton.epsilon_closure({"q0"}))
)

while True:
    word = input("\nEnter a word (or exit): ")

    if word == "exit":
        break

    result = automaton.simulate(word)

    print(json.dumps(result, indent=4))