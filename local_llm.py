from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct",
    dtype="auto",
)

messages = [
    {"role": "system", "content": "You are a helpful cook. Answer briefly."},
    {"role": "user", "content": "How do you make simple creamy mushroom pasta?"},
]

result = generator(messages, max_new_tokens=100, return_full_text=False)

print("===== Local model reply =====")
print(result[0]["generated_text"])

idea = [
    {
        "role": "user",
        "content": "Invent a new soup. Give its name and describe it in one sentence.",
    },
]

for temperature in [0.2, 1.5]:
    print("===== temperature:", temperature, "=====")

    for i in range(3):
        result = generator(
            idea,
            max_new_tokens=40,
            do_sample=True,
            temperature=temperature,
            return_full_text=False,
        )
        print("Run", i + 1, ":", result[0]["generated_text"])