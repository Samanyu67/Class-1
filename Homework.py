import nltk
from nltk.chat.util import Chat, reflections

# Define pairs of inputs and corresponding AI responses
pairs = [
    [r"hi|hello|hey", ["Hello!", "Hey there!", "Hi! How can I help you today?"]],
    [r"what is your name?", ["I am a simple AI chatbot.", "You can call me Buddy."]],
    [r"how are you?", ["I'm doing great, thank you!", "I am fully functional and ready to help!"]],
    [r"what can you do?", ["I can chat with you and answer basic questions!"]],
    [r"quit", ["Goodbye! Have a great day.", "Bye! Take care."]]
]

def start_chat():
    print("Hi! I am your new chatbot. Type 'quit' to exit.")
    # Create the chatbot instance
    chatbot = Chat(pairs, reflections)
    # Start the conversation loop
    chatbot.converse()

if __name__ == "__main__":
    start_chat()
