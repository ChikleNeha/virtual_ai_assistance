"""Number guessing game (FR-09)."""
import random

LOW, HIGH, MAX_TRIES = 1, 20, 5


def play_guessing_game(input_fn=input, secret: int | None = None) -> str:
    """Run one game. `secret` can be injected so tests are deterministic."""
    secret = secret if secret is not None else random.randint(LOW, HIGH)
    print(f"I'm thinking of a number between {LOW} and {HIGH}. "
          f"You have {MAX_TRIES} tries.")
    for attempt in range(1, MAX_TRIES + 1):
        raw = input_fn(f"Guess #{attempt}: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("That's not a whole number -- you lose a try for that one!")
            continue
        if guess == secret:
            return f"You got it in {attempt} tries! The number was {secret}."
        print("Higher!" if guess < secret else "Lower!")
    return f"Out of tries! The number was {secret}. Type 'game' to play again."
