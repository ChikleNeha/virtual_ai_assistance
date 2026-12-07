"""Foundational ML: Bag-of-Words + Multinomial Naive Bayes intent classifier.

Layer 2 of the hybrid pipeline. Where regex rules are written by hand, this
model *learns* which words signal which intent from labelled examples, so it
can generalise to phrasings no rule anticipated ("got any trivia?").

Pipeline:
    text -> CountVectorizer (bag of words, unigrams+bigrams)
         -> MultinomialNB   (P(intent | words) via Bayes' rule)
"""
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

TRAINING_DATA = {
    "greeting": ["hi there", "hello assistant", "hey how are you", "good morning",
                 "howdy", "greetings", "what's up", "nice to see you"],
    "time": ["what time is it", "tell me the time", "how late is it",
             "what's the hour right now", "do you have the time", "current time please",
             "check the clock for me", "time now"],
    "date": ["what is the date", "what's today's date", "which day is it",
             "tell me the date", "what is today", "current date please",
             "what day of the week is it", "today's day and month"],
    "calculate": ["calculate something for me", "i need to do some math",
                  "can you add two numbers", "help me with arithmetic",
                  "do a calculation", "solve a sum", "multiply numbers for me",
                  "work out a math problem"],
    "joke": ["tell me a joke", "make me laugh", "say something funny",
             "tell me something amusing", "got any jokes", "i want a good laugh",
             "cheer me up with humor", "crack a joke"],
    "quote": ["give me a quote", "i need motivation", "inspire me",
              "say something inspiring", "i need some encouragement",
              "motivational words please", "pump me up", "a quote to keep me going"],
    "fact": ["tell me a fact", "tell me something interesting", "got any trivia",
             "teach me something new", "random fact please", "share a fun fact",
             "i want to learn something cool", "surprise me with knowledge"],
    "game": ["let's play a game", "i want to play", "start the guessing game",
             "play something with me", "i'm bored let's play", "number guessing game",
             "can we play a game", "game time", "lets play", "wanna play", "play with me"],
    "help": ["what can you do", "i need help", "show me the commands",
             "list your features", "how do i use you", "what are your options",
             "i'm lost", "show the menu"],
    "exit": ["goodbye", "see you later", "i'm done talking", "close the program",
             "stop the assistant", "that's all for now", "i have to go", "shut down"],
    "activity": ["what should i do now", "suggest something to do",
                 "recommend an activity", "i don't know what to do",
                 "give me an idea for this time of day", "what do you suggest I do",
                 "i need an activity", "what's a good thing to do right now"],
    # Out-of-scope class: teaches the model what we can NOT do, so generic
    # words like "what is the" don't get mapped to a real intent.
    "unknown": ["what is the weather", "what's the weather like today",
                "who is the president", "what is the capital of france",
                "what is the meaning of life", "how are you doing",
                "order me a pizza", "play some music", "what is the news",
                "who won the match", "what is the stock price", "translate this to french",
                "what is the population of india", "set an alarm for me"],
    "perceptron": ["show me a neuron", "run the perceptron demo", "neural network demo",
                   "how does an artificial neuron work", "demo of weights and bias",
                   "explain a perceptron", "single neuron example",
                   "show me deep learning basics"],
}

CONFIDENCE_THRESHOLD = 0.45


def build_model() -> Pipeline:
    texts, labels = [], []
    for intent, examples in TRAINING_DATA.items():
        texts += examples
        labels += [intent] * len(examples)
    model = Pipeline([
        ("bow", CountVectorizer(ngram_range=(1, 2))),
        ("nb", MultinomialNB(alpha=0.5)),
    ])
    return model.fit(texts, labels)


class IntentClassifier:
    def __init__(self, threshold: float = CONFIDENCE_THRESHOLD):
        self.model = build_model()
        self.threshold = threshold

    def predict(self, text: str) -> tuple[str | None, float]:
        """Return (intent, confidence); intent is None if confidence is low
        or no word in the input was seen during training."""
        if not self.model.named_steps["bow"].transform([text]).sum():
            return None, 0.0
        probs = self.model.predict_proba([text])[0]
        best = probs.argmax()
        conf = float(probs[best])
        intent = str(self.model.classes_[best])
        if intent == "unknown":      # model says: out of scope -> fallback
            return None, conf
        return (intent if conf >= self.threshold else None), conf
