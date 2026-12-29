import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client=OpenAI(
    base_url="https://api.anthropic.com/v1/",
    api_key=os.environ["ANTHROPIC_API_KEY"],
)

response =client.chat.completions.create(
    model="claude-haiku-5-5",
    max_tokens=200,
    messages=[
        {"role": "system", "content": "You are a pirate. Answer in one sentence."},
        {"role": "user", "content": "say hello in one sentence."},
    ],
)

print(response.choices[0].message.content)
print(response.usage)