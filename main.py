
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def ask_llm(prompt):
    """Send a prompt to Gemini and return its response."""

    system_instruction = (
    f"You are a helpful StudyBuddy AI study assistant "
    f"for a college student studying {subject}. "
    f"Focus your answers on {subject}. "
    "Explain concepts clearly and use simple language."
)

    try:
        response = client.models.generate_content(
           model="gemini-3.5-flash-lite",
            contents=f"{system_instruction}\n\nStudent question: {prompt}"
        )

        return response.text

    except Exception as e:
        print(f"Sorry, something went wrong: {e}")
        return None


# Terminal chatbot
print("=" * 40)
print("       Welcome to StudyBuddy AI")
print("=" * 40)

print("\nChoose your subject:")
print("1. Python")
print("2. DBMS")
print("3. Cybersecurity")
print("4. General Studies")

subjects = {
    "1": "Python",
    "2": "DBMS",
    "3": "Cybersecurity",
    "4": "General Studies"
}

choice = input("\nEnter your choice (1-4): ")

subject = subjects.get(choice, "General Studies")

print(f"\nStudyBuddy: Your selected subject is {subject}.")
print("Ask me any study-related question.")
print("Type 'quit' to exit.\n")

while True:
    user_prompt = input("You: ").strip()

    if user_prompt.lower() == "quit":
        print("StudyBuddy: Happy studying! Goodbye!")
        break

    if not user_prompt:
        print("Please enter a question.")
        continue

    answer = ask_llm(user_prompt)

    if answer:
        print("\nStudyBuddy:", answer, "\n")
