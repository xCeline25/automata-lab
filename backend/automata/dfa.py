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

    def simulate(self, word):
        current = self.initial_state
        path = [current]
        steps = []

        for symbol in word:

            if symbol not in self.alphabet:
                return {
                    "accepted": False,
                    "path": path,
                    "steps": steps,
                    "last_state": current,
                    "error": "Invalid symbol"
                }

            transition = (current, symbol)

            if transition not in self.transitions:
                return {
                    "accepted": False,
                    "path": path,
                    "steps": steps,
                    "last_state": current,
                    "error": "Missing transition"
                }

            next_state = self.transitions[transition]

            steps.append({
                "from": current,
                "symbol": symbol,
                "to": next_state
            })

            current = next_state
            path.append(current)

        return {
            "accepted": current in self.final_states,
            "path": path,
            "steps": steps,
            "last_state": current,
            "error": None
        }
    def validate(self):
        
        errors = []

        # Check that the set of states is not empty
        if not self.states:
            errors.append("The set of states cannot be empty")

        # Check the initial state
        if self.initial_state not in self.states:
            errors.append("Initial state does not exist")

        # Check final states
        if not self.final_states.issubset(self.states):
            errors.append("Some final states do not exist")

        # Check the alphabet
        if "ε" in self.alphabet or "" in self.alphabet:
            errors.append("Epsilon is not allowed in a DFA alphabet")

        # Check transitions
        for (source, symbol), destination in self.transitions.items():

            if source not in self.states:
                errors.append(f"Unknown source state: {source}")

            if symbol not in self.alphabet:
                errors.append(f"Unknown symbol: {symbol}")

            if destination not in self.states:
                errors.append(
                    f"Unknown destination state: {destination}"
                )

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }