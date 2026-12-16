class DFA:
    def __init__(
        self,
        states,
        alphabet,
        transitions,
        initial_state,
        final_states
    ):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = final_states

    def accepts(self, word):
        current = self.initial_state

        for symbol in word:
            if symbol not in self.alphabet:
                return False

            transition = (current, symbol)

            if transition not in self.transitions:
                return False

            current = self.transitions[transition]

        return current in self.final_states