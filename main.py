
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("🤖 ChatBot: Type 'quit', 'exit', 'bye' to stop\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["quit", "bye", "exit"]:
        print("🤖 ChatBot: GoodBye! See You later")
        break

    print("🤖 ChatBot: ", end="", flush=True)

    stream = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a helpful chatbot."},
            {"role": "user", "content": user_input}
        ],
        stream=True
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)

    print()