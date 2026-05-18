import re
import random
import string
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# ── Download required NLTK data (one-time) ──────────────────────────────────
for pkg in ["punkt", "stopwords", "wordnet", "punkt_tab"]:
    nltk.download(pkg, quiet=True)

lemmatizer = WordNetLemmatizer()
STOP_WORDS = set(stopwords.words("english"))

# ── Knowledge base: intent → (patterns, responses) ──────────────────────────
INTENTS = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "howdy", "greetings", "sup", "what's up"],
        "responses": [
            "Hello! How can I help you today?",
            "Hi there! What's on your mind?",
            "Hey! Ask me anything.",
        ],
    },
    "farewell": {
        "patterns": ["bye", "goodbye", "see you", "later", "quit", "exit", "farewell"],
        "responses": [
            "Goodbye! Have a great day!",
            "See you around!",
            "Take care!",
        ],
    },
    "thanks": {
        "patterns": ["thanks", "thank you", "thank", "appreciate", "cheers"],
        "responses": [
            "You're welcome!",
            "Happy to help!",
            "Anytime!",
        ],
    },
    "name": {
        "patterns": ["your name", "who are you", "what are you", "call you"],
        "responses": [
            "I'm NLPBot, your AI assistant built with NLTK!",
            "They call me NLPBot. Nice to meet you!",
        ],
    },
    "help": {
        "patterns": ["help", "support", "assist", "what can you do", "capabilities"],
        "responses": [
            "I can answer questions, have a conversation, and help with general topics. Just ask!",
            "Ask me anything! I understand natural language and do my best to respond helpfully.",
        ],
    },
    "weather": {
        "patterns": ["weather", "temperature", "rain", "sunny", "forecast", "climate"],
        "responses": [
            "I don't have real-time data, but you can check weather.com for the latest forecast!",
            "For current weather, try a weather app or website. I can chat about climate in general though!",
        ],
    },
    "time": {
        "patterns": ["time", "date", "today", "current time", "what day"],
        "responses": [
            "I don't have a clock, but your device's system clock is always accurate!",
        ],
    },
    "joke": {
        "patterns": ["joke", "funny", "laugh", "humor", "entertain"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
            "Why did the AI go to therapy? Too many deep issues. 😄",
            "I told a joke about NLP once. Nobody got the context.",
        ],
    },
    "nlp": {
        "patterns": [
            "nlp", "natural language", "processing", "nltk", "spacy",
            "tokenize", "lemmatize", "stemming",
        ],
        "responses": [
            "NLP (Natural Language Processing) lets computers understand human language. NLTK is a popular Python library for it!",
            "Great topic! NLP tasks include tokenization, POS tagging, named entity recognition, and sentiment analysis.",
        ],
    },
    "python": {
        "patterns": ["python", "programming", "code", "script", "developer"],
        "responses": [
            "Python is fantastic for NLP! Libraries like NLTK, spaCy, and Transformers make it powerful.",
            "Python's simplicity and rich ecosystem make it the go-to language for AI and NLP projects.",
        ],
    },
}

# ── NLP helpers ──────────────────────────────────────────────────────────────

def preprocess(text: str) -> list[str]:
    """Lowercase, tokenize, remove punctuation & stopwords, lemmatize."""
    text = text.lower().translate(str.maketrans("", "", string.punctuation))
    tokens = word_tokenize(text)
    return [
        lemmatizer.lemmatize(t)
        for t in tokens
        if t not in STOP_WORDS and t.isalpha()
    ]


def match_intent(tokens: list[str]) -> str | None:
    """Return the best-matching intent key, or None."""
    scores: dict[str, int] = {}
    for intent, data in INTENTS.items():
        patterns = [lemmatizer.lemmatize(p.lower()) for p in data["patterns"]]
        # also split multi-word patterns into individual lemmatized words
        pattern_words: set[str] = set()
        for p in patterns:
            pattern_words.update(p.split())
        hit = sum(1 for t in tokens if t in pattern_words)
        if hit:
            scores[intent] = hit
    return max(scores, key=scores.get) if scores else None


def get_response(user_input: str) -> str:
    tokens = preprocess(user_input)
    intent = match_intent(tokens)

    if intent:
        return random.choice(INTENTS[intent]["responses"])

    # Fallback: echo key nouns back
    meaningful = [t for t in tokens if len(t) > 3]
    if meaningful:
        return (
            f"Interesting — you mentioned '{meaningful[0]}'. "
            "Could you elaborate? I'm still learning!"
        )
    return "I'm not sure I understood that. Could you rephrase?"


# ── Main REPL ────────────────────────────────────────────────────────────────

def main():
    print("=" * 50)
    print("  NLPBot — AI Chatbot powered by NLTK")
    print("  Type 'exit' or 'quit' to stop.")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit", "bye"}:
            print("Bot: Goodbye! 👋")
            break

        response = get_response(user_input)
        print(f"Bot: {response}")


if __name__ == "__main__":
    main()