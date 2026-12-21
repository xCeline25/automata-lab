from dataclasses import dataclass

from .nfa import NFA, EPSILON
from .regex_parser import (
    to_postfix,
    is_literal,
    CONCAT,
    EMPTY
)


@dataclass
class Fragment:
    start: str
    end: str

class Thompson:

    def __init__(self):
        self.states = set()
        self.alphabet = set()
        self.transitions = {}
        self.counter = 0

    def new_state(self):
        state = f"q{self.counter}"

        self.counter += 1
        self.states.add(state)

        return state

    def add_transition(self, source, symbol, destination):

        key = (source, symbol)

        if key not in self.transitions:
            self.transitions[key] = set()

        self.transitions[key].add(destination)

        if symbol != EPSILON:
            self.alphabet.add(symbol)


    def literal(self, symbol):

        start = self.new_state()
        end = self.new_state()

        if symbol != EMPTY:
            self.add_transition(
                start,
                symbol,
                end
            )

        return Fragment(start, end)

    def concatenate(self, left, right):

        self.add_transition(
            left.end,
            EPSILON,
            right.start
        )

        return Fragment(
            left.start,
            right.end
        )

    def union(self, left, right):

        start = self.new_state()
        end = self.new_state()

        self.add_transition(
            start, EPSILON, left.start
        )

        self.add_transition(
            start, EPSILON, right.start
        )

        self.add_transition(
            left.end, EPSILON, end
        )

        self.add_transition(
            right.end, EPSILON, end
        )

        return Fragment(start, end)

    def star(self, fragment):

        start = self.new_state()
        end = self.new_state()

        self.add_transition(
            start, EPSILON, fragment.start
        )

        self.add_transition(
            start, EPSILON, end
        )

        self.add_transition(
            fragment.end, EPSILON, fragment.start
        )

        self.add_transition(
            fragment.end, EPSILON, end
        )

        return Fragment(start, end)

    def build(self, regex):

        postfix = to_postfix(regex)

        # Reset the builder for each expression
        self.states = set()
        self.alphabet = set()
        self.transitions = {}
        self.counter = 0

        stack = []

        for token in postfix:

            if is_literal(token):

                stack.append(
                    self.literal(token)
                )

            elif token == "*":

                fragment = stack.pop()

                stack.append(
                    self.star(fragment)
                )

            elif token == CONCAT:

                right = stack.pop()
                left = stack.pop()

                stack.append(
                    self.concatenate(left, right)
                )

            elif token == "|":

                right = stack.pop()
                left = stack.pop()

                stack.append(
                    self.union(left, right)
                )

        if len(stack) != 1:
            raise ValueError("Invalid regular expression")

        fragment = stack.pop()

        return NFA(
            states=self.states.copy(),
            alphabet=self.alphabet.copy(),
            transitions={
                key: destinations.copy()
                for key, destinations
                in self.transitions.items()
            },
            initial_state=fragment.start,
            final_states={fragment.end}
        )

def regex_to_nfa(regex):
    return Thompson().build(regex)