# ============================================================
# Citizen Support Chatbot – AI Powered (Hugging Face API)
# Project 3 of 3 – Portfolio Part b
# Author: [Your Name]
# Date: April 2026
# Description: An AI-powered chatbot that uses the Hugging Face
#              API to answer citizen questions about council
#              services. Unlike Project 1 (keyword matching),
#              this uses a real AI language model to generate
#              responses to any question.
# ============================================================

# --- Step 1: Import the libraries we need ---
# requests  : lets Python send messages to web APIs
# json      : helps us read the API's response

import requests
import json

# --- Step 2: Set up the Hugging Face API ---
# Hugging Face is a free platform that hosts AI models.
# We use their free "Inference API" to send questions to a model.
#
# TO USE THIS:
#   1. Go to huggingface.co and create a free account
#   2. Go to Settings > Access Tokens
#   3. Create a new token (select "Read" permission)
#   4. Paste your token below replacing YOUR_TOKEN_HERE

API_TOKEN = "YOUR_TOKEN_HERE"

# We are using a model called "google/flan-t5-base"
# It is a free, small but capable AI model that answers questions well.
# It lives on Hugging Face's servers — we just send it our question.

MODEL_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"

# --- Step 3: Set up a helpful system context ---
# We tell the AI what kind of assistant it is.
# This helps it give more relevant answers about council services.

CONTEXT = """You are a helpful citizen support assistant for a local council in the UK. 
You help citizens with questions about local services such as bin collection, 
parking permits, council tax, housing, voting, NHS services, and planning permission. 
Give clear, helpful and concise answers."""

# --- Step 4: Define the function that calls the AI ---

def ask_ai(user_question):
    # Combine our context with the user's question
    # This gives the AI the background it needs
    full_prompt = f"{CONTEXT}\n\nCitizen question: {user_question}\nAnswer:"

    # Set up the request headers (includes our API token for authentication)
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    # Set up the data we are sending to the API
    payload = {
        "inputs": full_prompt,
        "parameters": {
            "max_new_tokens": 150,    # Maximum length of the answer
            "temperature": 0.7,       # How creative the answer is (0=safe, 1=creative)
            "do_sample": True         # Allow the model to vary its answers
        }
    }

    # Send the request to the Hugging Face API
    try:
        response = requests.post(MODEL_URL, headers=headers, json=payload, timeout=30)

        # Check if the request was successful
        if response.status_code == 200:
            # The API returns a list — we take the first result
            result = response.json()

            # Extract just the generated text
            if isinstance(result, list) and len(result) > 0:
                answer = result[0].get("generated_text", "")

                # Clean up the answer — remove the prompt we sent
                if "Answer:" in answer:
                    answer = answer.split("Answer:")[-1].strip()

                return answer if answer else "I was unable to generate an answer. Please try again."

        elif response.status_code == 401:
            return "Error: Invalid API token. Please check your Hugging Face token."

        elif response.status_code == 503:
            return "The AI model is currently loading. Please wait 20 seconds and try again."

        else:
            return f"Error connecting to AI: Status code {response.status_code}"

    except requests.exceptions.Timeout:
        return "The request timed out. Please check your internet connection and try again."

    except requests.exceptions.ConnectionError:
        return "Could not connect to the API. Please check your internet connection."


# --- Step 5: Fallback keyword answers ---
# If the API is unavailable, we fall back to our keyword system
# from Project 1. This makes the chatbot more reliable.

fallback_answers = {
    "bin": "To report a missed bin collection, visit your local council website.",
    "parking": "Apply for a parking permit through your local council website.",
    "council tax": "Council tax can be paid online through your local council website.",
    "vote": "Register to vote at gov.uk/register-to-vote.",
    "pothole": "Report a pothole using the form on your local council website.",
    "housing": "Contact your local council housing department to join the housing register.",
    "gp": "Find your nearest GP at nhs.uk using the GP finder tool.",
    "passport": "Renew your passport at gov.uk/renew-adult-passport.",
}

def get_fallback_answer(question):
    question_lower = question.lower()
    for keyword, answer in fallback_answers.items():
        if keyword in question_lower:
            return f"(Fallback answer) {answer}"
    return "I'm sorry, I don't have information on that. Please visit your local council website."


# --- Step 6: Run the chatbot ---

def run_chatbot():
    print("=" * 60)
    print("  Citizen Support Chatbot – AI Powered")
    print("  Powered by Hugging Face (google/flan-t5-base)")
    print("  Type your question or type 'quit' to exit.")
    print("=" * 60)
    print()

    # Check if the token has been set
    if API_TOKEN == "YOUR_TOKEN_HERE":
        print("NOTE: You have not set your Hugging Face API token yet.")
        print("The chatbot will use fallback keyword answers instead.")
        print("To enable full AI: add your token to the API_TOKEN variable.")
        print()
        use_api = False
    else:
        use_api = True

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "quit":
            print("Chatbot: Thank you for using the Citizen Support Chatbot. Goodbye!")
            break

        if user_input == "":
            print("Chatbot: Please type a question and press Enter.")
            print()
            continue

        print("Chatbot: Thinking...")

        if use_api:
            answer = ask_ai(user_input)
        else:
            answer = get_fallback_answer(user_input)

        print(f"Chatbot: {answer}")
        print()


# --- Step 7: Start the program ---

if __name__ == "__main__":
    run_chatbot()
