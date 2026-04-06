def clean_text(text):
    text = text.lower()
    text = text.replace("m", "am")
    text = text.replace("im", "i am")
    return text

def get_intent(user_input, training_data):
    user_words = set(clean_text(user_input).split())
    best_match = None
    max_score = 0

    for sentence, intent in training_data:
        words = set(clean_text(sentence).split())
        score = len(user_words & words) / len(words)
        if score > max_score:
            max_score = score
            best_match = intent

    return best_match