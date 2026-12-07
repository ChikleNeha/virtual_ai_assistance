"""Greeting and name capture (FR-01, FR-02)."""
import re

ASSISTANT_NAME = "Mini Alexa"


def clean_name(raw: str) -> str:
    """Strip filler like 'my name is' / "I'm" and tidy capitalisation."""
    raw = raw.strip()
    raw = re.sub(r"^(my name is|i am|i'm|im|call me|it's|its|this is)\s+", "",
                 raw, flags=re.IGNORECASE)
    raw = re.sub(r"[^A-Za-z' \-]", "", raw).strip()
    return raw.title() if raw else "Friend"


def get_user_name(input_fn=input) -> str:
    """Ask for the user's name once at startup."""
    print(f"{ASSISTANT_NAME}: Hi! I'm {ASSISTANT_NAME}. What's your name?")
    return clean_name(input_fn("You: "))


def build_greeting(name: str) -> str:
    return f"Nice to meet you, {name}! Type 'help' to see what I can do."


def respond_greeting(name: str) -> str:
    return f"Hello, {name}! How can I help you today?"
