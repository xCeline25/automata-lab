from backend.automata.dfa import DFA
import json

# Create the automaton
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

# Interactive simulation
while True:
    word = input("Enter a word (or exit): ")

    if word == "exit":
        break

    result = automaton.simulate(word)

    # Display the detailed simulation
    print(json.dumps(result, indent=4))

    # Display the acceptance result
    if result["accepted"]:
        print("Accepted")
    else:
        print("Rejected")

    print("-" * 40)


validation = automaton.validate()

if not validation["valid"]:
    print("Invalid automaton:")

    for error in validation["errors"]:
        print("-", error)

    exit(1)

print("Automaton successfully validated!")    