"""Rule-based NLU: keyword matching + regular expressions.

Layer 1 of the hybrid intent pipeline. Rules are fast, precise and easy to
explain, but only catch phrasings we thought of in advance. Anything they
miss is passed to the ML classifier (intent_model.py).
"""
import re
from calculator import parse_expression

# Order matters: first match wins. Greeting is last so that
# "hi, what time is it?" is routed to 'time', not 'greeting'.
RULES = [
    ("exit",       r"\b(exit|quit|bye|goodbye)\b"),
    ("help",       r"\b(help|commands|menu|what can you do)\b"),
    ("perceptron", r"\b(perceptron|neuron)\b"),
    ("activity",   r"\b(activity|what should i do|recommend|suggest)\b"),
    ("time",       r"\btime\b|\bclock\b"),
    ("date",       r"\bdate\b|\bwhat day\b|\btoday\b"),
    ("joke",       r"\b(jokes?|funny|laugh)\b"),
    ("quote",      r"\b(quotes?|motivat\w*|inspir\w*)\b"),
    ("fact",       r"\bfacts?\b"),
    ("game",       r"\b(game|games|guess|guessing)\b"),
    ("greeting",   r"^(hi|hello|hey|yo|good (morning|afternoon|evening))\b"),
]
COMPILED = [(intent, re.compile(p)) for intent, p in RULES]
CALC_WORDS = re.compile(r"\b(calculate|compute|calc)\b")


def normalise(text: str) -> str:
    """Lowercase, trim, collapse whitespace."""
    return re.sub(r"\s+", " ", text.lower().strip())


def match_intent(text: str) -> str | None:
    """Return an intent name, or None if no rule fires."""
    text = normalise(text)
    if not text:
        return None
    # A "number operator number" pattern is a calculation, wherever it sits.
    if parse_expression(text) or CALC_WORDS.search(text):
        # Let 'exit'/'help' win over a stray calculate keyword.
        if not re.search(r"\b(exit|quit|help)\b", text):
            return "calculate"
    for intent, pattern in COMPILED:
        if pattern.search(text):
            return intent
    return None
