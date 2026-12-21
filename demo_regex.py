from backend.automata.thompson import regex_to_nfa

from backend.automata.regex_parser import (
    add_concatenation,
    to_postfix
)


print("AutomataLab - Regular Expression Engine")

regex = input("Enter a regular expression: ")

try:

    nfa = regex_to_nfa(regex)

    dfa = nfa.determinize()

    minimal = dfa.minimize()

except ValueError as error:

    print("Error:", error)
    raise SystemExit(1)


print("\nExplicit concatenation:",
      add_concatenation("".join(regex.split())))

print("Postfix:", to_postfix(regex))

print("Alphabet:", sorted(nfa.alphabet))

print("NFA states:", len(nfa.states))
print("DFA states:", len(dfa.states))
print("Minimal DFA states:", len(minimal.states))


while True:

    word = input("\nEnter a word (or exit): ")

    if word == "exit":
        break

    print("NFA:", nfa.accepts(word))
    print("DFA:", dfa.accepts(word))
    print("Minimal DFA:", minimal.accepts(word))