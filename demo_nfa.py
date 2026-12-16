from backend.automata.nfa import NFA
import json

automaton = NFA(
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

validation = automaton.validate()

if not validation["valid"]:
    print(validation["errors"])
    raise SystemExit(1)

print("NFA Simulator")
print("Language: binary words ending with 01")

while True:
    word = input("\nEnter a word (or exit): ")

    if word == "exit":
        break

    result = automaton.simulate(word)

    print(json.dumps(result, indent=4))

    if result["accepted"]:
        print("Accepted")
    else:
        print("Rejected")