# Virtual AI Assistant (Mini Alexa)

Console assistant with a hybrid intent pipeline:

    input -> normalise -> [1] regex/keyword rules -> [2] Naive Bayes (BoW) -> handler -> reply
                                                     (only if no rule matched)

| File | Role |
|---|---|
| `main.py` | Entry point and input/response loop |
| `nlu.py` | Layer 1: keyword + regex intent matching |
| `intent_model.py` | Layer 2: scikit-learn `CountVectorizer` + `MultinomialNB` |
| `executor.py` | Hybrid routing and dispatch to feature handlers |
| `greetings.py`, `datetime_utils.py`, `calculator.py`, `content.py`, `game.py`, `ai_concepts.py`, `help_menu.py` | Feature modules (FR-01 to FR-14) |
| `test_assistant.py` | Unit tests |

## Run
    pip install -r requirements.txt
    python main.py
    python -m unittest -v

Type `debug on` to see which layer (rule or ML, with confidence) classified each message.
Try: `how late is it`, `say something amusing`, `got any trivia`, `what is 6 times 7`.

## Design notes
- Rules run first: precise and explainable. ML only handles phrasings the rules miss.
- The model includes an `unknown` class (weather, news, etc.) plus a 0.45 confidence
  threshold, so out-of-scope input hits the friendly fallback instead of a wrong intent.
- Calculator parses with regex and never uses `eval()`.
- If scikit-learn isn't installed, the assistant still runs on rules alone.
- Limitation: the training set is tiny (~100 phrases), so ML accuracy is a demo-level
  proof of concept. Add more examples to `TRAINING_DATA` to improve it.

## PRD note
The PRD lists scikit-learn as out of scope; the ML layer follows the added instructions.
Delete `intent_model.py` to get a PRD-compliant, stdlib-only build (it degrades gracefully).
