import os
import requests

api_key = os.getenv("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

def ask_groq(prompt):
    data = {
        "model": "openai/gpt-oss-120b",
        "messages": [{"role": "user", "content": prompt}]
    }
    res = requests.post(url, headers=headers, json=data)
    if res.status_code == 200:
        return res.json()["choices"][0]["message"]["content"]
    return f"Error: {res.status_code}"

print("--- Call 1: Python List ---")
print(ask_groq("Explain Python List in 2 sentences."))

print("\n--- Call 2: Python Dictionary ---")
print(ask_groq("Explain Python Dictionary in 2 sentences."))