from collections import deque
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
    
    def reachable_states(self):
        visited = {self.initial_state}
        queue = deque([self.initial_state])

        while queue:
            current = queue.popleft()

            for symbol in self.alphabet:
                transition = (current, symbol)

                if transition in self.transitions:
                    next_state = self.transitions[transition]

                    if next_state not in visited:
                        visited.add(next_state)
                        queue.append(next_state)

        return visited
    
    def unreachable_states(self):
        return self.states - self.reachable_states()

    def remove_unreachable_states(self):
        reachable = self.reachable_states()

        new_transitions = {
            (source, symbol): destination

            for (source, symbol), destination
            in self.transitions.items()

            if source in reachable
            and destination in reachable
        }

        return DFA(
            states=reachable,
            alphabet=self.alphabet.copy(),
            transitions=new_transitions,
            initial_state=self.initial_state,
            final_states=self.final_states & reachable
        )
    
    def is_complete(self):
        for state in self.states:
            for symbol in self.alphabet:
                if (state, symbol) not in self.transitions:
                    return False

        return True
    
    def missing_transitions(self):
        missing = []

        for state in self.states:
            for symbol in self.alphabet:
                if (state, symbol) not in self.transitions:
                    missing.append((state, symbol))

        return missing

    def complete(self):
        new_states = self.states.copy()
        new_transitions = self.transitions.copy()

        missing = self.missing_transitions()

        if missing:
            # Create a unique sink state
            sink = "sink"

            while sink in new_states:
                sink += "_"

            new_states.add(sink)

            # Add missing transitions
            for state, symbol in missing:
                new_transitions[(state, symbol)] = sink

            # Add self-loops to the sink state
            for symbol in self.alphabet:
                new_transitions[(sink, symbol)] = sink

        return DFA(
            states=new_states,
            alphabet=self.alphabet.copy(),
            transitions=new_transitions,
            initial_state=self.initial_state,
            final_states=self.final_states.copy()
        )

    def minimize(self):
        # Step 1: Complete the DFA and remove unreachable states
        dfa = self.complete().remove_unreachable_states()

        # Step 2: Initial partition
        partition = [
            dfa.final_states.copy(),
            dfa.states - dfa.final_states
        ]

        # Remove empty groups
        partition = [
            group for group in partition if group
        ]

        alphabet = sorted(dfa.alphabet)

        # Step 3: Partition refinement
        while True:

            state_to_group = {
                state: index
                for index, group in enumerate(partition)
                for state in group
            }

            new_partition = []

            for group in partition:

                signatures = {}

                for state in group:

                    signature = tuple(
                        state_to_group[
                            dfa.transitions[(state, symbol)]
                        ]
                        for symbol in alphabet
                    )

                    if signature not in signatures:
                        signatures[signature] = set()

                    signatures[signature].add(state)

                new_partition.extend(
                    signatures.values()
                )

            # Stop when the partition is stable
            if len(new_partition) == len(partition):
                partition = new_partition
                break

            partition = new_partition

        # Step 4: Assign names to the new states
        state_names = {}

        for index, group in enumerate(partition):
            for state in group:
                state_names[state] = f"M{index}"

        # Step 5: Build the minimized DFA
        new_states = set(state_names.values())
        new_transitions = {}

        for group in partition:

            representative = next(iter(group))

            source = state_names[representative]

            for symbol in alphabet:

                destination = dfa.transitions[
                    (representative, symbol)
                ]

                new_transitions[(source, symbol)] = (
                    state_names[destination]
                )

        new_initial_state = state_names[
            dfa.initial_state
        ]

        new_final_states = {
            state_names[state]
            for state in dfa.final_states
        }

        return DFA(
            states=new_states,
            alphabet=dfa.alphabet.copy(),
            transitions=new_transitions,
            initial_state=new_initial_state,
            final_states=new_final_states
        )

    def complement(self):
        dfa = self.complete()

        return DFA(
            states=dfa.states.copy(),
            alphabet=dfa.alphabet.copy(),
            transitions=dfa.transitions.copy(),
            initial_state=dfa.initial_state,
            final_states=dfa.states - dfa.final_states
        )

    def product(self, other, condition):

        if self.alphabet != other.alphabet:
            raise ValueError(
                "Automata must have the same alphabet"
            )

        a = self.complete()
        b = other.complete()

        initial = (
            a.initial_state,
            b.initial_state
        )

        state_names = {initial: "P0"}
        queue = deque([initial])

        transitions = {}
        final_states = set()

        while queue:

            current = queue.popleft()

            p, q = current

            current_name = state_names[current]

            # Determine if the product state is final
            if condition(
                p in a.final_states,
                q in b.final_states
            ):
                final_states.add(current_name)

            for symbol in sorted(a.alphabet):

                destination = (
                    a.transitions[(p, symbol)],
                    b.transitions[(q, symbol)]
                )

                # Discover a new product state
                if destination not in state_names:

                    state_names[destination] = (
                        f"P{len(state_names)}"
                    )

                    queue.append(destination)

                transitions[(current_name, symbol)] = (
                    state_names[destination]
                )

        return DFA(
            states=set(state_names.values()),
            alphabet=a.alphabet.copy(),
            transitions=transitions,
            initial_state="P0",
            final_states=final_states
        )

    def union(self, other):
        return self.product(
            other,
            lambda a, b: a or b
        )


    def intersection(self, other):
        return self.product(
            other,
            lambda a, b: a and b
        )


    def difference(self, other):
        return self.product(
            other,
            lambda a, b: a and not b
        )


    def symmetric_difference(self, other):
        return self.product(
            other,
            lambda a, b: a != b
        )