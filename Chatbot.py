# Project 1 creating a static chatbot 
"""
    _summary_logic_
    1. Input loop- continuously asks user for input using while loop
    2. Sanitize input- removes punctuation, handle case of multiple spaces
    3. Knowledge base- create a dictionary of keywords and responses (5+ intents)
    4. Response- use the knowledge base to respond to the user
    5. Fallback- Default response if user input doesn't match any keywords
    6. Output response- print the chatbot's response to the user
    7. End loop- end the loop when user input is 'exit'
"""

# Imports
import re
import random
# Dictionary of keywords and responses
knowledge_base = {
    'hello': ['Hello! How can I help you?', 'Hi! What can I do for you?', 'Greetings! How can I assist you today?'],
    'goodbye': ['Goodbye! Have a great day!', 'See you soon!', 'Have a wonderful day!'],
    'weather': ['What is the weather like today?', 'How is the weather today?', 'What is the weather forecast for today?'],
    'order': ['I can order you a pizza.', 'I can order you a burger.', 'I can order you a salad.'],
    'exit': ['Goodbye!', 'See you later!', 'Bye!'],
    # Add more intents and responses as needed
    'help': ['I can help you with various tasks. What do you need assistance with?', 'I am here to help you. What can I do for you?', 'How can I assist you today?'],
    'pizza': ['I can order you a pizza.', 'I can make you a pizza.'],
    'what is your name': ['I am a chatbot. I do not have a name.', 'You can call me Chatbot.', 'I am an AI assistant.'],
    'how are you': ['I am doing well, thank you!', 'I am fine, how about you?', 'I am good, thanks for asking!'],
    'what can you do': ['I can answer your questions, help you with tasks, and have a conversation with you.', 'I can assist you with various tasks and provide information on a wide range of topics.', 'I am here to help you with anything you need.'],
    'can you help me': ['Of course! I am here to assist you.', 'I am always ready to help you with whatever you need.', 'I am here to help you with any questions or tasks you may have.']
}

# Main function
def main():
    #Input loop
    while True:
        # Get user input
        user_input = input("You: ")
        
        # Sanitize the inputs
        user_input = user_input.lower()
        # Remove punctuation and handle case of multiple spaces
        user_input = re.sub('[^a-zA-Z0-9 ]', '', user_input)
        # removing the whitespaces
        user_input = user_input.replace(' ', '')
        
        # Check if user input is 'exit'
        if user_input == 'exit':
            break
        
        if user_input in knowledge_base:
            # If user input is a key in the dictionary, print the corresponding value
            print(knowledge_base[user_input][random.randint(0, len(knowledge_base[user_input]) - 1)])
            
        else:
            # If user input is not a key in the dictionary, print the fallback response
            print(knowledge_base['exit'])

if __name__ == '__main__':
    main()
    
        