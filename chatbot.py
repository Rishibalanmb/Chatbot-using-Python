import re
import random

class SimpleChatbot:
    def __init__(self):
        self.name = "BLACKBOXAI Bot"
        # Pre-compile patterns to avoid re.compile runtime errors
        self.pattern_replies = [
            (re.compile(r'hello|hi|hey'), [
                'Hello! How can I help you today?',
                'Hi there! What is on your mind?',
                'Hey! Nice to meet you.'
            ]),
            (re.compile(r'how are you'), [
                'I am doing great, thanks for asking!',
                'Fantastic! How about you?',
                'All good here. What about you?'
            ]),
            (re.compile(r'bye|goodbye|exit|quit|see you|farewell'), [
                'Goodbye! Have a great day!',
                'See you later!',
                'Bye! Take care.',
                'Take care!'
            ]),
            (re.compile(r'what is your name|who are you|what are you'), [
                f'I am {self.name}! Nice to chat with you.',
                f'{self.name} at your service!',
                'Call me BLACKBOXAI Bot.'
            ]),
            (re.compile(r'weather|rain|sunny|cloudy|hot|cold'), [
                "I am not connected to weather services, but I hope it is nice where you are! ☀️",
                "Weather chat? Tell me your location next time!",
                "Sunny vibes here in code land! 🌤️"
            ]),
            (re.compile(r'ai|artificial|intelligence|machine|learning|ai engineer|neural|network|deep learning'), [
                "Awesome career choice! Start with Python, then TensorFlow/PyTorch. Practice on Kaggle!",
                "AI engineering is booming. Learn ML basics, build projects like this chatbot!",
                "As an AI bot, I approve! Check freeCodeCamp or fast.ai courses."
            ]),
            (re.compile(r'joke|funny|haha|laugh|tell me a joke'), [
                "Why did the programmer quit? Too much bytecode! 😂",
                "AI joke: Why do programmers prefer dark mode? Light attracts bugs! 🐛",
                "Knock knock. Who is there? AI. AI who? AI am here to chat!"
            ]),
            (re.compile(r'time|clock|what time|hour'), [
                "I do not have a real-time clock, but it is always time to chat! ⏰",
                "Check your system clock - or ask me something fun!",
                "Time flies when coding! What else?"
            ]),
            (re.compile(r'(help|\\?|commands)'), [
                "I can chat about greetings, how I am, name, weather, AI/career, jokes, time, bye. Try 'tell me a joke'!",
                "Topics: hello, AI, weather, jokes. Type 'bye' to exit.",
                "Help: Ask anything - I will respond best I can!"
            ]),
            (re.compile(r'.*'), [
                'Interesting! Tell me more.',
                'I see. What do you think about that?',
                'Hmm, can you elaborate?',
                "That is cool! Anything else?",
                'Tell me more about that!'
            ])
        ]

    def get_response(self, user_input):
        user_input_lower = user_input.lower().strip()
        for pattern, replies in self.pattern_replies:
            if pattern.match(user_input_lower):
                return random.choice(replies)
        return "Sorry, I did not understand that."

def main():
    bot = SimpleChatbot()
    print(f"Chatbot ({bot.name}) started! Type 'bye' to exit.")
    print("-" * 50)
    
    while True:
        try:
            user_input = input("You: ")
            user_lower = user_input.lower().strip()
            if user_lower in ['bye', 'goodbye', 'exit', 'quit']:
                print(f"Bot: {bot.get_response(user_input)}")
                break
            response = bot.get_response(user_input)
            print(f"Bot: {response}")
        except KeyboardInterrupt:
            print("\nBot: Goodbye!")
            break
        except Exception as e:
            print(f"Bot: Oops: {str(e)}")

if __name__ == "__main__":
    main()
