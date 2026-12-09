from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": "You are a patient Python tutor. Answer in 3 lines."
        },
        {
            "role": "user",
            "content": "What is a list comprehension?"
        }
    ],
    temperature=0.7,
    top_p=0.9,
    max_tokens=200
)

print(resp.choices[0].message.content)