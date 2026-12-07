"""Run with: python -m unittest -v"""
import unittest
from datetime import datetime
import nlu, calculator, ai_concepts, game
from executor import Assistant


class TestRules(unittest.TestCase):
    def test_intents(self):
        cases = {
            "what time is it": "time", "today's date": "date", "tell me a joke": "joke",
            "give me a quote": "quote", "random fact": "fact", "play a game": "game",
            "help": "help", "bye": "exit", "hello": "greeting",
            "hi, what time is it?": "time", "calculate 12 + 8": "calculate",
            "what is 6 times 7": "calculate", "asdkfj": None,
        }
        for text, expected in cases.items():
            self.assertEqual(nlu.match_intent(text), expected, text)


class TestCalculator(unittest.TestCase):
    def test_ops(self):
        self.assertEqual(calculator.calculate("calculate 12 + 8"), "The result is 20")
        self.assertEqual(calculator.calculate("5 - 8"), "The result is -3")
        self.assertEqual(calculator.calculate("6 x 7"), "The result is 42")
        self.assertEqual(calculator.calculate("7 / 2"), "The result is 3.5")
        self.assertEqual(calculator.calculate("10 divided by 4"), "The result is 2.5")

    def test_errors(self):
        self.assertIn("divide by zero", calculator.calculate("calculate 5 / 0"))
        self.assertIn("Try something", calculator.calculate("calculate banana"))


class TestML(unittest.TestCase):
    def setUp(self):
        self.bot = Assistant("Neha")

    def test_ml_generalises(self):
        # phrasings that the regex rules do NOT catch
        for text, expected in {"how late is it": "time", "say something amusing": "joke",
                               "i need encouragement": "quote", "got any trivia": "fact"}.items():
            self.assertIsNone(nlu.match_intent(text), text)
            self.assertEqual(self.bot.classify(text)[0], expected, text)

    def test_out_of_scope_falls_back(self):
        for text in ["what is the weather", "who is the president", "play some music"]:
            self.assertIn("type 'help'", self.bot.respond(text)[0], text)

    def test_gibberish_falls_back(self):
        reply, done = self.bot.respond("asdkfj")
        self.assertIn("type 'help'", reply)
        self.assertFalse(done)


class TestFlow(unittest.TestCase):
    def test_exit_and_name(self):
        bot = Assistant("Neha")
        reply, done = bot.respond("exit")
        self.assertTrue(done); self.assertIn("Neha", reply)
        self.assertIn("Neha", bot.respond("hello")[0])

    def test_game_win_and_lose(self):
        answers = iter(["abc", "10", "3"])
        self.assertIn("got it", game.play_guessing_game(lambda _: next(answers), secret=3))
        self.assertIn("Out of tries", game.play_guessing_game(lambda _: "1", secret=9))

    def test_perceptron_and_activity(self):
        self.assertEqual(ai_concepts.neuron([1, 1, 1]), 1)
        self.assertEqual(ai_concepts.neuron([0, 0, 0]), 0)
        self.assertNotEqual(ai_concepts.recommend_activity(datetime(2026, 1, 1, 8)),
                            ai_concepts.recommend_activity(datetime(2026, 1, 1, 23)))

    def test_debug_mode(self):
        bot = Assistant("Neha"); bot.respond("debug on")
        self.assertIn("via rule", bot.respond("joke")[0])


if __name__ == "__main__":
    unittest.main()
