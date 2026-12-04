"""Number guessing game with attempt limits and input validation."""

import random


def play_guessing_game(user_name: str = "", low: int = 1, high: int = 20, max_attempts: int = 5) -> str:
    secret = random.randint(low, high)
    prefix = f"{user_name}, I'm" if user_name else "I'm"
    print(f"Assistant: {prefix} thinking of a number between {low} and {high}. You have {max_attempts} tries.")

    for attempt in range(1, max_attempts + 1):
        while True:
            raw_guess = input(f"Guess {attempt}/{max_attempts} ({low}-{high}): ").strip()
            try:
                guess = int(raw_guess)
                break
            except ValueError:
                print(f"Assistant: Please enter a whole number between {low} and {high}.")

        if guess == secret:
            return f"Spot on! You guessed {secret} in {attempt} {'try' if attempt == 1 else 'tries'}."
        if guess < secret:
            print("Assistant: Higher!")
        else:
            print("Assistant: Lower!")

    return f"Out of tries! The number I was thinking of was {secret}."