"""Help menu (FR-10)."""

COMMANDS = [
    ("time", "show current time"),
    ("date", "show current date"),
    ("calculate", "do a calculation, e.g. calculate 12 + 8"),
    ("joke", "tell a joke"),
    ("quote", "motivational quote"),
    ("fact", "random fact"),
    ("game", "play number guessing game"),
    ("activity", "rule-based activity suggestion"),
    ("perceptron", "single-neuron demo"),
    ("debug on/off", "show how each message was classified"),
    ("exit", "quit the assistant"),
]


def format_help() -> str:
    lines = ["Here's what I can do (plain English works too!):"]
    lines += [f"  - {name:<14}{desc}" for name, desc in COMMANDS]
    return "\n".join(lines)
