class NFA:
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


    def move(self, current_states, symbol):
        next_states = set()

        for state in current_states:
            destinations = self.transitions.get(
                (state, symbol),
                set()
            )

            next_states.update(destinations)

        return next_states    

    def accepts(self, word):
        current_states = {self.initial_state}

        for symbol in word:

            if symbol not in self.alphabet:
                return False

            current_states = self.move(
                current_states,
                symbol
            )

            if not current_states:
                return False

        return bool(
            current_states & self.final_states
        )

    def simulate(self, word):
        current_states = {self.initial_state}

        path = [sorted(current_states)]
        steps = []

        for symbol in word:

            if symbol not in self.alphabet:
                return {
                    "accepted": False,
                    "path": path,
                    "steps": steps,
                    "last_states": sorted(current_states),
                    "error": "Invalid symbol"
                }

            next_states = self.move(
                current_states,
                symbol
            )

            steps.append({
                "from": sorted(current_states),
                "symbol": symbol,
                "to": sorted(next_states)
            })

            current_states = next_states
            path.append(sorted(current_states))

        return {
            "accepted": bool(
                current_states & self.final_states
            ),
            "path": path,
            "steps": steps,
            "last_states": sorted(current_states),
            "error": None
        }

    def validate(self):
        errors = []

        if not self.states:
            errors.append("The set of states cannot be empty")

        if self.initial_state not in self.states:
            errors.append("Initial state does not exist")

        if not self.final_states.issubset(self.states):
            errors.append("Some final states do not exist")

        if "ε" in self.alphabet or "" in self.alphabet:
            errors.append("Epsilon cannot belong to the alphabet")

        for (source, symbol), destinations in self.transitions.items():

            if source not in self.states:
                errors.append(f"Unknown source state: {source}")

            if symbol not in self.alphabet:
                errors.append(f"Unknown symbol: {symbol}")

            if not isinstance(destinations, set):
                errors.append("Destinations must be a set")
                continue

            for destination in destinations:
                if destination not in self.states:
                    errors.append(
                        f"Unknown destination: {destination}"
                    )

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }