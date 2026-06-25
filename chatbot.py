import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API Key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Store Conversation History
chat_history = []

while True:

    # Get User Input
    question = input("\nAsk Anything (type 'exit' to quit): ")

    # Exit Chat
    if question.lower() == "exit":
        print("Goodbye! 👋")
        break

    # Store User Message
    chat_history.append(f"User: {question}")

    # Create Full Prompt using Conversation History
    full_prompt = "\n".join(chat_history)

    # Send Prompt to Gemini
    response = model.generate_content(full_prompt)

    # Store AI Response
    chat_history.append(f"AI: {response.text}")

    # Display AI Response
    print("\nAI:")
    print(response.text)