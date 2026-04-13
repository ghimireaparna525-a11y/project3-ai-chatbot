# Project 3 – Citizen Support Chatbot (AI Powered)

**Portfolio Part b – Complex AI Project**  
**Author:** [Your Name]  
**Date:** April 2026  
**University:** University of Bradford  

---

## What this project does

This is an AI-powered chatbot that uses a real language model hosted on **Hugging Face** to answer any citizen question about local council services. Unlike Project 1 (which only matched keywords), this version sends the question to an actual AI model that understands natural language and generates a proper answer.

It uses the **google/flan-t5-base** model via the free Hugging Face Inference API.

If the API is unavailable, the chatbot automatically falls back to the keyword system from Project 1 — making it more reliable.

---

## How this is different from Project 1

| Feature | Project 1 (keyword) | Project 3 (AI powered) |
|---|---|---|
| How it works | Matches keywords in your question | Sends question to a real AI model |
| Can answer new questions | Only if keywords match | Yes — understands natural language |
| Needs internet | No | Yes (to call the API) |
| AI library used | None | Hugging Face API |
| Complexity | Simple | Complex |

---

## How to set it up

**Step 1 — Install the requests library**
```
pip install requests
```

**Step 2 — Get a free Hugging Face API token**
1. Go to [huggingface.co](https://huggingface.co) and create a free account
2. Click your profile picture → **Settings** → **Access Tokens**
3. Click **New token**, give it a name, select **Read** permission
4. Copy the token

**Step 3 — Add your token to the script**

Open `citizen_chatbot_ai.py` and find this line near the top:
```python
API_TOKEN = "YOUR_TOKEN_HERE"
```
Replace `YOUR_TOKEN_HERE` with your actual token.

**Step 4 — Run the script**
```
python citizen_chatbot_ai.py
```

> **Note:** If you do not set a token, the chatbot still works using the fallback keyword system from Project 1.

---

## Example conversation

```
============================================================
  Citizen Support Chatbot – AI Powered
  Powered by Hugging Face (google/flan-t5-base)
  Type your question or type 'quit' to exit.
============================================================

You: My neighbours have been dumping rubbish on the street, what can I do?
Chatbot: Thinking...
Chatbot: You can report fly tipping to your local council using their 
online reporting form. Provide as much detail as possible including 
the location and if possible take a photo as evidence.

You: quit
Chatbot: Thank you for using the Citizen Support Chatbot. Goodbye!
```

---

## How it works — explained simply

1. The user types a question
2. The script adds a short instruction telling the AI it is a citizen support assistant
3. It sends the combined text to the Hugging Face API over the internet
4. The AI model on Hugging Face's servers reads the question and generates an answer
5. The answer is sent back and displayed to the user

This is called calling an **API (Application Programming Interface)** — a way for your program to use a service that lives on someone else's server. This is how most real AI applications work in industry.

---

## What I learnt from this project

This was the most challenging of the three projects and taught me the most.

**Key things I learnt:**

- **What an API is** — a way to use a remote service from your own code. Instead of running the AI on my own computer, I send a request to Hugging Face's servers and they do the heavy work.
- **How to use the requests library** — to send HTTP requests from Python, which is a fundamental skill for working with web services and data sources.
- **What a language model is** — unlike Project 1 which just matched words, a language model has been trained on huge amounts of text and can understand the meaning of a question and generate a relevant answer.
- **The importance of fallback systems** — real applications need to handle errors gracefully. If the API is down or the token is wrong, the chatbot still works using the simpler keyword system.
- **What a system prompt / context is** — by telling the AI "you are a citizen support assistant", we guide its answers to be more relevant. This is the basis of how tools like ChatGPT are customised for different purposes.

---

## Reflection on all three projects

Looking back across all three projects, I can see a clear progression:

- **Project 1** taught me the basic logic of a chatbot — if/else matching
- **Project 2** taught me how to use an existing AI library (TextBlob) to analyse text automatically
- **Project 3** taught me how to connect to a real AI model via an API — the way most real AI applications actually work

All three projects connect directly to my group project building a conversational AI agent for citizen support. Starting with the simple version helped me understand what the more advanced system in our group project is actually doing under the hood.

---

## Files in this repository

| File | Description |
|---|---|
| `citizen_chatbot_ai.py` | Main Python script |
| `README.md` | This file |

---

## Progression across the three projects

| Project | Type | Technology |
|---|---|---|
| Project 1 – Keyword chatbot | Simple | Plain Python logic |
| Project 2 – Sentiment analyser | Semi-complex | TextBlob NLP library |
| Project 3 – AI API chatbot | Complex | Hugging Face API + real AI model |
