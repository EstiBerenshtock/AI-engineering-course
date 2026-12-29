import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

client = OpenAI(
    base_url="https://api.anthropic.com/v1/",
    api_key=os.environ["ANTHROPIC_API_KEY"],
)

SYSTEM_PROMPT = """You answer questions about a document.
Rules:
- Answer only from the document. Do not use outside knowledge and do not guess.
- In quote, copy the exact passage that supports the answer, word for word.
- If the answer is not in the document, set found to false, leave quote empty,
  and set answer to: I can't find that in the document.
- When you do find the answer, write it in the language of the question."""


class FileAnswer(BaseModel):
    answer: str
    quote: str
    found: bool


def normalize(text):
    return " ".join(text.split())


path = sys.argv[1]
question = sys.argv[2]

with open(path, encoding="utf-8") as file:
    document = file.read()

user_message = f"""--- DOCUMENT START ---
{document}
--- DOCUMENT END ---

Question: {question}"""

response = client.chat.completions.parse(
    model="claude-haiku-5-5",
    max_tokens=2000,
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ],
    response_format=FileAnswer,
)

result = response.choices[0].message.parsed

print("Found:", result.found)
print("Answer:", result.answer)
print("Quote:", result.quote)

if result.found:
    quote = normalize(result.quote)
    if quote and quote in normalize(document):
        print("Quote check: OK")
    else:
        print("WARNING: the quote was not found in the document!")

print(response.usage)