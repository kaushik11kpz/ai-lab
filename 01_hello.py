# from dotenv import load_dotenv   # like reading appsettings / env config
# import anthropic

# load_dotenv()                    # loads .env into environment variables
# client = anthropic.Anthropic()   # picks up ANTHROPIC_API_KEY automatically

# response = client.messages.create(
#     model="claude-sonnet-5-5",
#     max_tokens=500,
#     messages=[
#         {"role": "user", "content": "Explain idempotency in payments in 3 sentences."}
#     ],
# )

# print(response.content[0].text)
# print("Input tokens:", response.usage.input_tokens)
# print("Output tokens:", response.usage.output_tokens)


from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("MISTRAL_API_KEY")
)

response = client.chat.completions.create(
    model="mistralai/mistral-large-4-1t-a52b",  # Example model ID
    messages=[
        {
            "role": "user",
            "content": "Tell me about Accenture"
        }
    ],
    max_tokens=500
)

print(response.choices[0].message.content)

print("Input tokens:", response.usage.prompt_tokens)
print("Output tokens:", response.usage.completion_tokens)
