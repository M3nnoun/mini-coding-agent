from groq import Groq
from dotenv import load_dotenv

load_dotenv()

ai = Groq()
res = ai.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(res.choices[0].message.content)