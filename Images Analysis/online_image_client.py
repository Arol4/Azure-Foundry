from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
import os

load_dotenv()

resource_endpoint = os.getenv("RESOURCE_ENDPOINT_2652")
deployment_name = "gpt-4.1-mini"
token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

client = OpenAI(
    base_url=resource_endpoint,
    api_key=token_provider
)

image_url = "https://i.pinimg.com/736x/c6/b0/0a/c6b00a852c4d4c0239db5d2217402179.jpg"

response = client.responses.create(
    model=deployment_name,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What is in this image? Provide 3 bullet points."},
                {"type": "input_image", "image_url": image_url}
            ],
        }
    ],
)

print(response.output_text)