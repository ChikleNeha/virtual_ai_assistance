"""Predefined quotes, jokes and facts (FR-06, FR-07, FR-08)."""
import random

QUOTES = [
    "The best way to predict the future is to create it.",
    "Small steps every day add up to big results.",
    "You don't have to be great to start, but you have to start to be great.",
    "Mistakes are proof that you are trying.",
    "Done is better than perfect.",
    "Stay curious -- every expert was once a beginner.",
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do Python programmers wear glasses? Because they can't C.",
    "I would tell you a UDP joke, but you might not get it.",
    "There are 10 kinds of people: those who understand binary and those who don't.",
    "Why was the function sad? It didn't get any arguments.",
]

FACTS = [
    "The first computer bug was an actual moth found in a Harvard Mark II in 1947.",
    "Python is named after Monty Python, not the snake.",
    "The perceptron, an early neural network unit, was introduced in 1958.",
    "Honey never spoils -- edible honey has been found in ancient tombs.",
    "A day on Venus is longer than a year on Venus.",
]


def get_random_quote() -> str:
    return random.choice(QUOTES)


def get_random_joke() -> str:
    return random.choice(JOKES)


def get_random_fact() -> str:
    return random.choice(FACTS)
