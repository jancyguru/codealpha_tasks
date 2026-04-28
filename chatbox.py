# Simple Chatbot (Python)

#This is a basic command-line chatbot built using Python.

# Features
#- Responds to greetings
#- Handles simple conversation
#- Exit with 'bye'

def chatbox():
    
    while True:
        user_input=input("YOU:").strip().lower()
        if user_input=="hello" or  user_input=="hai":
            print("Chat Box : Hi!")
            
        elif user_input=="how are you":
            print("Chat Box : I'm fine, thanks!")
            
        elif user_input=="bye":
            print("Chat Box : Goodbye!")
            break
        else:
            print("Chat Box : Sorry,I don't understand your that")
            
chatbox()
