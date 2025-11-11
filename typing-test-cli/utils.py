import os
import time
import random
import json

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

def get_text():
    """Return a random sentence for typing."""
    sentences = ["The quick brown fox jumps over the lazy dog.",
        "Python is a powerful and easy to learn programming language.",
        "Typing fast requires practice and focus.",
        "Artificial intelligence is shaping the future of technology.",
        "Consistency beats motivation every single day."
        ]
    return random.choice(sentences)

def calculate_results(original, typed, start_time, end_time):
    """calculate WPM and accuracy."""
    total_time = end_time - start_time
    words = len(original.split())
    wpm = (words/total_time)*60

    correct_chars = 0
    for i, c in enumerate(typed):
        if i < len(original) and c == original[i]:
            correct_chars += 1

    accuracy = (correct_chars / len(original)) * 100
    return round(wpm, 2), round(accuracy, 2), round(total_time, 2)

def save_result(result):
    """Save typing test result to JSON file."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f, indent=4)

    #safely load existing data
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        # if  the file is empty or broken, start fresh
        data = []            

    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    data.append(result)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)                    
