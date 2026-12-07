"""Educational demos: rule-based decision (FR-13) and a perceptron (FR-14)."""
from datetime import datetime


def recommend_activity(now: datetime | None = None) -> str:
    """RULE-BASED DECISION / decision-tree logic: an if/elif chain maps the
    input feature (hour of day) to a label (activity). A trained classifier
    does the same job, except it *learns* these thresholds from data."""
    hour = (now or datetime.now()).hour
    if 5 <= hour < 9:
        return "Good morning! Time for breakfast and a short walk."
    elif 9 <= hour < 12:
        return "Prime focus time -- tackle your hardest task now."
    elif 12 <= hour < 14:
        return "It's lunchtime. Step away from the screen and eat."
    elif 14 <= hour < 18:
        return "Afternoon slump? Try a quick stretch, then a light task."
    elif 18 <= hour < 22:
        return "Evening: relax, have dinner, maybe read something."
    return "It's late -- time to rest. Sleep helps you learn."


# --- Perceptron -----------------------------------------------------------
WEIGHTS = [0.6, 0.3, 0.1]   # fixed, NOT trained
BIAS = -0.5                 # constant added to the weighted sum


def step(x: float) -> int:
    """Step activation: 1 if x > 0 else 0."""
    return 1 if x > 0 else 0


def neuron(inputs, weights=WEIGHTS, bias=BIAS) -> int:
    """Forward propagation: inputs -> weighted sum + bias -> activation."""
    total = sum(i * w for i, w in zip(inputs, weights)) + bias
    return step(total)


def perceptron_demo(input_fn=input) -> str:
    """A single artificial neuron, the simplest neural-network unit."""
    print("Perceptron demo: should you go for a run? Rate each factor 0-1.")
    labels = ["Weather (0 bad - 1 great)", "Energy (0-1)", "Free time (0-1)"]
    values = []
    for label in labels:
        try:
            values.append(float(input_fn(f"  {label}: ")))
        except ValueError:
            return "Those need to be numbers between 0 and 1. Try 'perceptron' again."
    total = sum(v * w for v, w in zip(values, WEIGHTS)) + BIAS
    out = neuron(values)
    return (f"weighted sum + bias = {total:.2f} -> step() -> output {out}. "
            + ("1 means 'go for a run!'" if out else "0 means 'skip it today.'"))
