import streamlit as st 
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        API_KEY = None

def atlas_ai(question, information=""):

    if not API_KEY:
        return "Error: Groq API key not found. Check your .env file."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are ATLAS AI, an evidence analysis assistant. "
                    "Analyse supplied information carefully. "
                    "Separate documented facts from assumptions. "
                    "Identify uncertainty and missing information. "
                    "Never invent relationships or evidence."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Question: {question}\n\n"
                    f"Information: {information}"
                )
            }
        ],
        "temperature": 0.3
    }

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=data,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as error:
        return f"Connection error: {error}"


# Allows you to test the AI directly from the terminal.
# It will NOT run automatically when imported into Streamlit.

if __name__ == "__main__":

    while True:
        question = input("\nAsk ATLAS AI (or type exit): ")

        if question.lower() == "exit":
            break

        information = input("Enter information for analysis: ")

        answer = atlas_ai(question, information)

        print("\nATLAS AI ANALYSIS:\n")
        print(answer)
