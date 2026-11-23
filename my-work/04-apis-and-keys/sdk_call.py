import os

import anthropic
from dotenv import load_dotenv

load_dotenv()  # copies the values from .env into environment variables

client = anthropic.Anthropic()  # finds ANTHROPIC_API_KEY by itself
MODEL = os.environ.get("LLM_MODEL", "claude-sonnet-5")

try:
    response = client.messages.create(
        model=MODEL,
        max_tokens=256,
        messages=[{"role": "user", "content": "What is a neural network in one sentence?"}],
    )
    print(response.content[0].text)
except anthropic.APIStatusError as e:
    print("The API said no.")
    print("Status code:", e.status_code)
    print("Error body:", e.body)