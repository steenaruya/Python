import os, json, requests

api_key = os.getenv("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

with open("tickets.json") as f:
    tickets = json.load(f)

print("--- JSON OUTPUT FORMAT TEST ---\n")
valid_json_count = 0

for ticket in tickets:
    data = {
        "model": "openai/gpt-oss-120b",
        "temperature": 0,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": "Return ONLY a JSON object with key 'category'. Categories: Billing, Technical, Account."},
            {"role": "user", "content": ticket["text"]}
        ]
    }
    res = requests.post(url, headers=headers, json=data).json()
    content = res["choices"][0]["message"]["content"]
    
    try:
        parsed = json.loads(content)
        if "category" in parsed:
            valid_json_count += 1
            print(f"Ticket {ticket['id']} Output: {parsed}")
    except Exception as e:
        print(f"Ticket {ticket['id']} invalid JSON: {content}")

print(f"\nValid JSON Score: {valid_json_count}/{len(tickets)}")