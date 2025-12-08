# structuring intents using domain model

intents = {
    "greeting": {
        "keywords": ["hello", "hi", "hey"],
        "responses": ["hey there", "yo", "greetings to you"]
    },
    "how_are_you": {
        "keywords": ["how are you", "how doing", "are you okay", "things"],
        "responses": ["I'm doing great!", "Feeling awesome, thanks for asking!"]
    },
    "weather": {
        "keywords": ["weather", "temperature", "hot", "cold"],
        "responses": ["I'm not sure, but you can check online!", "Feels like a good day to code :)"]
    },
    "goodbye": {
        "keywords": ["bye", "goodbye", "see you"],
        "responses": ["Goodbye!", "See you soon!", "Take care!"]
    }
}

# response selector
import random

def get_response(user_input):
    user_input = user_input.lower()

    best_intent = None
    best_score = 0

    for intent, data in intents.items():
        score = 0
        for keyword in data["keywords"]:
            if keyword in user_input:
                score += len(keyword)

        if score > best_score:
            best_score = score
            best_intent = intent

    if best_intent:
        return random.choice(intents[best_intent]["responses"])

    return "I'm not sure what you want to say, please type again"

print(f'chatbot: hi i am python chatbot.\n Type "bye" to exit.')

while True:
    user = input("user: ")

    if user.lower() == "bye":
        print(f'chatbot: Bye.')
        break

    print(f'chatbot: {get_response(user)}')        