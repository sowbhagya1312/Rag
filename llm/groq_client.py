from openai import OpenAI
from config import GROQ_API_KEY

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def ask_groq(context, question):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Answer only from the given context."},
            {"role": "user", "content": f"""
Context:
{context}

Question:
{question}
"""}
        ]
    )
    return response.choices[0].message.content