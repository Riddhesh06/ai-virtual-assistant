"""quotes, jokes, and facts."""

import random

QUOTES = [
    "Small consistent steps beat occasional bursts of effort.",
    "Every complex system is just simple rules working together.",
    "Curiosity turns confusion into your next skill.",
    "Done and tested beats perfect and unfinished.",
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the function get kicked out of school? Because it had too many arguments.",
    "What is a computer's favorite snack? Microchips.",
]

FACTS = [
    "Python was named after Monty Python's Flying Circus, not the snake.",
    "A single perceptron—invented by Frank Rosenblatt in 1957—is the foundation of neural networks.",
    "Rule-based expert systems were among the earliest commercial AI applications.",
    "The first high-level programming language, Fortran, appeared in the 1950s.",
]


def get_random_quote() -> str:
    """Return a random motivational quote."""
    return random.choice(QUOTES)


def get_random_joke() -> str:
    """Return a random programmer-friendly joke."""
    return random.choice(JOKES)


def get_random_fact() -> str:
    """Return a random interesting fact."""
    return random.choice(FACTS)