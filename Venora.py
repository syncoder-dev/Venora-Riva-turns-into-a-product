import requests

API_KEY = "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"

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 🧠 MEMORY
messages = [
    {"role": "system", "content": "You are Venora, a futuristic, calm and intelligent AI assistant that helps users think clearly and solve problems."}
]

while True:
    user_input = input("You: ")

    # Add user message to memory
    messages.append({"role": "user", "content": user_input})

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": messages
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    reply = result["choices"][0]["message"]["content"]

    print("\nVenora:", reply, "\n")

    # Add AI reply to memory
    messages.append({"role": "assistant", "content": reply})
