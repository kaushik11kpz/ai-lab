from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ["MISTRAL_API_KEY"],  # raises an error if missing, instead of silently being None
)

MODEL = "mistralai/mistral-large-4-1t-a52b"