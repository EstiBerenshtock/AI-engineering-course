import json
import os
import time

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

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

question = (
    "A recipe for 12 pancakes needs 200 g flour, 2 eggs and 300 ml milk. "
    "I have 700 g flour, 5 eggs and 1000 ml milk. "
    "What is the maximum number of pancakes I can make, "
    "and how much of each ingredient is left?"
)

for model in ["claude-haiku-5-5", "claude-sonnet-5-6"]:
    start = time.time()
    response = client.chat.completions.create(
        model=model,
        max_tokens=2000,
        messages=[{"role": "user", "content": question}],
    )
    seconds = time.time() - start

    print("-----", model, "-----")
    print(response.choices[0].message.content)
    print("Seconds:", round(seconds, 1))
    print(response.usage)

print("===== 3a: ask for JSON =====")

for i in range(3):
    response = client.chat.completions.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[
            {
                "role": "system",
                "content": (
                    "Reply with JSON only. Use exactly two fields: "
                    "answer (string) and confidence (number from 0 to 1)."
                ),
            },
            {"role": "user", "content": "Can I replace eggs with banana in pancakes?"},
        ],
    )
    text = response.choices[0].message.content

    try:
        data = json.loads(text)
        print("Answer:", data["answer"])
        print("Confidence:", data["confidence"])
    except json.JSONDecodeError:
        print("Parsing failed. Raw reply:")
        print(text)

print("===== 3b: enforce the structure =====")


class Reply(BaseModel):
    answer: str
    confidence: float


response = client.chat.completions.parse(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[
        {"role": "user", "content": "Can I replace eggs with banana in pancakes?"},
    ],
    response_format=Reply,
)

result = response.choices[0].message.parsed
print("Answer:", result.answer)
print("Confidence:", result.confidence)
print(response.usage)