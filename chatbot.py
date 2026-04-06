import random
from training_data import training_data
from intent_matcher import get_intent

greeting_replies = ["Hello!", "Hi there!", "Hey! 😊"]

def handle_how_are_you(name):
    responses = [
        f"I'm doing great, {name}! 😊 How about you?",
        f"I'm fine, {name}! Thanks for asking 💙",
        f"All good here, {name}! What about you?"
    ]
    return random.choice(responses)

def extract_name(user_input):
    user_input = user_input.lower()
    if "my name is" in user_input:
        return user_input.replace("my name is", "").strip().title()
    elif "i am" in user_input:
        return user_input.replace("i am", "").strip().title()
    elif "this is" in user_input:
        return user_input.replace("this is", "").strip().title()
    else:
        return user_input.title()
    

def chatbot():
    print("🤖 ChatBot: Good morning! What is your name?")
    raw_name = input("You: ")
    name = extract_name(raw_name)
    print(f"🤖 ChatBot: Nice to meet you, {name}!\n")
    while True:
        user_input = input("You: ").lower()
        intent = get_intent(user_input, training_data)
        if intent is None:
            print("🤖 ChatBot: I'm not sure I understand. Can you rephrase?")
            continue
        if intent == "exit":
            print(f"🤖 ChatBot: Goodbye {name} 👋")
            break
        elif intent == "greeting":
            print("🤖 ChatBot:", random.choice(greeting_replies), name)
        elif intent == "how_are_you":
            print("🤖 ChatBot:", handle_how_are_you(name))
        elif intent == "happy":
            print(f"🤖 ChatBot: That’s great to hear, {name}! 😊")
        elif intent == "sad":
            print(f"🤖 ChatBot: I’m here for you, {name} 💙")
        elif intent == "thanks":
            print(f"🤖 ChatBot: You're welcome, {name}! 😊")
        else:
            print("🤖 ChatBot: Tell me more...")
if __name__ == "__main__":
    chatbot()