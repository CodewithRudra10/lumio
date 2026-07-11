from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("MESH_API_KEY"),
    base_url=os.getenv("MESH_BASE_URL")
)

try:
    response = client.chat.completions.create(
        model=os.getenv("MESH_MODEL"),
        messages=[
            {
                "role": "user",
                "content": "Reply with exactly: Mesh API is working."
            }
        ],
        max_tokens=20
    )

    print("SUCCESS:")
    print(response.choices[0].message.content)

except Exception as e:
    print("ERROR:")
    print(e)