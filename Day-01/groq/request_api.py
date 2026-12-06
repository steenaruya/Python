import os
import requests

api_key = os.getenv("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
data = {
    "model": "qwen/qwen3.8-27b",
    "messages": [{"role": "user", "content": "Explain Transformer architecture briefly."}]
}

response = requests.post(url, headers=headers, json=data)

print("HTTP Status Code:", response.status_code)
if response.status_code == 200:
    print("Response Text:")
    print(response.json()["choices"][0]["message"]["content"])
else:
    print("Error:", response.text)