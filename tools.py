from idealogy import client

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1000,
    tools=[{"type": "web_search_20250305", "name": "web_search"}],
    messages=[{"role": "user", "content": "What is today's date and what's the top news headline right now?"}]
)

print(response)