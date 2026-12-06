import os
import requests

api_key = os.getenv("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

messages = [
    {"role": "user", "content": "What is a loop in Python?"}
]

# Turn 1
data = {"model": "openai/gpt-oss-120b", "messages": messages}
res1 = requests.post(url, headers=headers, json=data).json()
ans1 = res1["choices"][0]["message"]["content"]
print("User: What is a loop in Python?")
print(f"AI: {ans1}\n")

# Store turn 1 response context for conversation history
messages.append({"role": "assistant", "content": ans1})
messages.append({"role": "user", "content": "Give me an example starting with 'for'."})

# Turn 2
data = {"model": "openai/gpt-oss-120b", "messages": messages}
res2 = requests.post(url, headers=headers, json=data).json()
ans2 = res2["choices"][0]["message"]["content"]
print("User: Give me an example starting with 'for'.")
print(f"AI: {ans2}")