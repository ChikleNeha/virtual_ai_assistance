"""Basic calculator (FR-05).

Parsing is done with regex and evaluation with plain arithmetic -- never
eval() -- so arbitrary user text can't execute code.
"""
import re

NUM = r"-?\d+(?:\.\d+)?"
# Spoken operators are rewritten to symbols before matching.
WORD_OPS = [
    (r"\bmultiplied by\b|\btimes\b", "*"),
    (r"\bdivided by\b|\bover\b", "/"),
    (r"\bplus\b", "+"),
    (r"\bminus\b", "-"),
]
EXPR = re.compile(rf"({NUM})\s*([+\-*/x×÷])\s*({NUM})", re.IGNORECASE)
HINT = "Try something like: calculate 12 + 8"


def _normalise(text: str) -> str:
    text = text.lower()
    for pattern, symbol in WORD_OPS:
        text = re.sub(pattern, f" {symbol} ", text)
    return text


def parse_expression(text: str):
    """Return (a, op, b) or None if no 'number operator number' is found."""
    m = EXPR.search(_normalise(text))
    if not m:
        return None
    a, op, b = m.groups()
    op = {"x": "*", "×": "*", "÷": "/"}.get(op.lower(), op)
    return float(a), op, float(b)


def _fmt(value: float) -> str:
    return str(int(value)) if value == int(value) else f"{value:.6g}"


def calculate(text: str) -> str:
    parsed = parse_expression(text)
    if parsed is None:
        return f"I couldn't find two numbers and an operator. {HINT}"
    a, op, b = parsed
    try:
        result = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}[op]
    except ZeroDivisionError:
        return "I can't divide by zero -- try a different number."
    return f"The result is {_fmt(result)}"
