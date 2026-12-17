from collections import deque
from .dfa import DFA

EPSILON = "ε"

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
        current_states = self.epsilon_closure(
            {self.initial_state}
        )

        for symbol in word:

            if symbol not in self.alphabet:
                return False

            next_states = self.move(
                current_states,
                symbol
            )

            current_states = self.epsilon_closure(
                next_states
            )

            if not current_states:
                return False

        return bool(
            current_states & self.final_states
        )
    
    def simulate(self, word):
        current_states = self.epsilon_closure(
            {self.initial_state}
        )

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

            moved_states = self.move(
                current_states,
                symbol
            )

            next_states = self.epsilon_closure(
                moved_states
            )

            steps.append({
                "from": sorted(current_states),
                "symbol": symbol,
                "move": sorted(moved_states),
                "epsilon_closure": sorted(next_states),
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

            if symbol not in self.alphabet and symbol != EPSILON:
                errors.append(f"Unknown symbol: {symbol}")

            if EPSILON in self.alphabet or "" in self.alphabet:
                errors.append("Epsilon cannot belong to the alphabet")    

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

    def epsilon_closure(self, states):
        closure = set(states)
        queue = deque(states)

        while queue:
            current = queue.popleft()

            destinations = self.transitions.get(
                (current, EPSILON),
                set()
            )

            for destination in destinations:

                if destination not in closure:
                    closure.add(destination)
                    queue.append(destination)

        return closure

    def determinize(self):
        initial = frozenset(
            self.epsilon_closure({self.initial_state})
        )

        state_names = {
            initial: "D0"
        }

        queue = deque([initial])

        dfa_transitions = {}
        dfa_final_states = set()

        while queue:
            current = queue.popleft()

            current_name = state_names[current]

            # Check if the current state is final
            if current & self.final_states:
                dfa_final_states.add(current_name)

            for symbol in sorted(self.alphabet):

                moved = self.move(current, symbol)

                destination = frozenset(
                    self.epsilon_closure(moved)
                )

                # Discover a new subset
                if destination not in state_names:

                    state_names[destination] = (
                        f"D{len(state_names)}"
                    )

                    queue.append(destination)

                destination_name = state_names[destination]

                dfa_transitions[
                    (current_name, symbol)
                ] = destination_name

        return DFA(
            states=set(state_names.values()),
            alphabet=self.alphabet.copy(),
            transitions=dfa_transitions,
            initial_state="D0",
            final_states=dfa_final_states
        )