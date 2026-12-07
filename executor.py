"""Task execution engine: hybrid intent detection + dispatch to handlers."""
import nlu
import greetings, datetime_utils, calculator, content, game, ai_concepts, help_menu

try:  # ML layer is optional so the assistant still runs without scikit-learn
    from intent_model import IntentClassifier
except ImportError:  # pragma: no cover
    IntentClassifier = None

FALLBACK = "I'm not sure I understood that -- type 'help' to see what I can do."


class Assistant:
    def __init__(self, name: str = "Friend", input_fn=input, debug: bool = False):
        self.name = name
        self.input_fn = input_fn
        self.debug = debug
        self.classifier = IntentClassifier() if IntentClassifier else None
        self.handlers = {
            "greeting":   lambda t: greetings.respond_greeting(self.name),
            "time":       lambda t: datetime_utils.get_current_time(),
            "date":       lambda t: datetime_utils.get_current_date(),
            "calculate":  lambda t: calculator.calculate(t),
            "quote":      lambda t: content.get_random_quote(),
            "joke":       lambda t: content.get_random_joke(),
            "fact":       lambda t: content.get_random_fact(),
            "game":       lambda t: game.play_guessing_game(self.input_fn),
            "help":       lambda t: help_menu.format_help(),
            "activity":   lambda t: ai_concepts.recommend_activity(),
            "perceptron": lambda t: ai_concepts.perceptron_demo(self.input_fn),
            "exit":       lambda t: f"Goodbye, {self.name}! Have a great day.",
        }

    def classify(self, text: str) -> tuple[str | None, str]:
        """Return (intent, source) where source is 'rule', 'ml' or 'none'."""
        intent = nlu.match_intent(text)
        if intent:
            return intent, "rule"
        if self.classifier:
            intent, conf = self.classifier.predict(nlu.normalise(text))
            if intent:
                return intent, f"ml ({conf:.0%})"
        return None, "none"

    def respond(self, text: str) -> tuple[str, bool]:
        """Return (reply, should_exit). Never raises on bad input."""
        cleaned = nlu.normalise(text)
        if cleaned in ("debug on", "debug off"):
            self.debug = cleaned.endswith("on")
            return f"Debug mode {'on' if self.debug else 'off'}.", False
        intent, source = self.classify(text)
        reply = self.handlers.get(intent, lambda t: FALLBACK)(text)
        if self.debug:
            reply = f"[intent={intent} via {source}]\n{reply}"
        return reply, intent == "exit"
