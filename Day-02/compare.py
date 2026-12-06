import os, json, requests

api_key = os.getenv("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

with open("tickets.json") as f:
    tickets = json.load(f)

print("--- ZERO-SHOT VS FEW-SHOT COMPARISON ---\n")

for ticket in tickets:
    # Zero-shot prompt
    z_data = {
        "model": "openai/gpt-oss-120b",
        "temperature": 0,
        "messages": [
            {"role": "system", "content": "Classify ticket into: Billing, Technical, Account."},
            {"role": "user", "content": ticket["text"]}
        ]
    }
    z_res = requests.post(url, headers=headers, json=z_data).json()
    z_pred = z_res["choices"][0]["message"]["content"].strip()

    # Few-shot prompt
    f_data = {
        "model": "openai/gpt-oss-120b",
        "temperature": 0,
        "messages": [
            {"role": "system", "content": "Classify tickets. Example: 'Refund needed' -> Billing. 'App broken' -> Technical."},
            {"role": "user", "content": ticket["text"]}
        ]
    }
    f_res = requests.post(url, headers=headers, json=f_data).json()
    f_pred = f_res["choices"][0]["message"]["content"].strip()

    print(f"Ticket ID {ticket['id']}: Expected={ticket['category']} | Zero-Shot={z_pred} | Few-Shot={f_pred}")