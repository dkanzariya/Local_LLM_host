import requests

url = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen3:0.6b",
    "messages": [

        # System Prompt
        {
            "role": "system",
            "content": """
                        You are seeking truth.
                        Be objective.
                        Distinguish facts, beliefs, and speculation.
                        """
        },

        # Memory Injection (simulated)
        {
            "role": "system",
            "content": """
                        Known user preferences:
                        - Interested in philosophy
                        - Prefers concise answers
                        """
        },

        # Retrieved Context / RAG (simulated)
        {
            "role": "system",
            "content": """
                        Retrieved Context:

                        Philosophical definitions of God vary:
                        - God: Creator and sustainer of the universe.
                        - God: Love.
                        """
        },
        # Few-shot Example
        {
            "role": "user",
            "content": "What is truth?"
        },
        {
            "role": "assistant",
            "content": "Truth is generally understood as a statement or belief that corresponds to reality."
        },

        # Conversation History
        {
            "role": "user",
            "content": "What is consciousness?"
        },
        {
            "role": "assistant",
            "content": "Consciousness is the subjective experience of awareness and perception."
        },

        # Current User Message
        {
            "role": "user",
            "content": "What is god?"
        }
    ],
    "stream": False
}

response = requests.post(url, json=payload)

if response.status_code == 200:
    data = response.json()

    if "message" in data:
        content = data["message"]["content"]

        with open("output.txt", "w", encoding="utf-8") as f:
            f.write(content)

        print("Response saved to output.txt")
    else:
        print("No 'message' field found:")
        print(data)
else:
    print(f"HTTP Error: {response.status_code}")
    print(response.text)