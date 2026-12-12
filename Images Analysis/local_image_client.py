from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
import os
import base64

load_dotenv()

resource_endpoint = os.getenv("RESOURCE_ENDPOINT_2652")
deployment_name = "gpt-4.1-mini"
token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

client = OpenAI(
    base_url=resource_endpoint,
    api_key=token_provider
)

image_path = "./images/" + input("Enter the image file name (with extension): ")
with open(image_path, "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")
extension = os.path.splitext(image_path)[1].lower()
prompt_text = input("Enter your prompt : ")
response = client.responses.create(
    model=deployment_name,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": prompt_text},
                {"type": "input_image", "image_url": f"data:image/{extension[1:]};base64,{image_data}"}
            ],
        }
    ],
)

print(response.output_text)