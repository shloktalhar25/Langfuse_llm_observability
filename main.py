import os
from dotenv import load_dotenv
from langfuse.openai import OpenAI


load_dotenv(override=True)

API_KEY = os.getenv("GROQ_API_KEY")



# initialize the openAi client for the groq model

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=API_KEY
)

# chat completion request

response  = client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {
            "role": "user",
            "content": "write about actual tools used by dev ops engineer"
        }
    ]
)


print(response.choices[0].message.content)