import random

def chatbot():
    print("ChatBot: Hi! How can I help you? (type 'bye' to exit)")
    
    while True:
        user = input("You: ").lower()
        
        if user == "bye":
            print("ChatBot: Bye! Have a nice day!")
            break
        elif "hi" in user or "hello" in user:
            print("ChatBot:", random.choice(["Hello!", "Hi there!", "Hey!"]))
        elif "service" in user:
            print("ChatBot:", random.choice(["We offer AI and data services.", "Our services include AI, ML, and data analysis."]))
        elif "price" in user or "cost" in user:
            print("ChatBot:", random.choice(["Prices depend on the project.", "We offer affordable rates."]))
        elif "time" in user:
            print("ChatBot:", random.choice(["It usually takes 1–2 months.", "Project time depends on the size."]))
        elif "thanks" in user or "thank" in user:
            print("ChatBot:", random.choice(["You're welcome!", "Glad to help!", "Anytime!"]))
        else:
            print("ChatBot:", random.choice(["Sorry, I didn’t get that.", "Please say that again."]))

chatbot()
