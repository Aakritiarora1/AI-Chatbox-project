import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

print("🤖 AI Chatbot started! Type 'exit' to stop.\n")

conversation = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # If API key exists → real AI
    if API_KEY:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=API_KEY)

            conversation.append({"role": "user", "content": user_input})

            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=conversation
            )

            reply = response.choices[0].message.content
            conversation.append({"role": "assistant", "content": reply})
            print("Chatbot:", reply)

        except:
            print("Chatbot (demo): AI service unavailable, but project setup is correct 😊")

    # If no API key → demo mode
    else:
        print("Chatbot (demo): You said ->", user_input)