import base64, os
from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

load_dotenv()

resource_endpoint = os.getenv("RESOURCE_ENDPOINT_6817")
deployment_name = "gpt-image-1.5"
token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

client = OpenAI(
    base_url=resource_endpoint,
    api_key=token_provider
)

img = client.images.generate(
    model=deployment_name,
    prompt="A cute baby polar bear",
    n=1,
    size="1024x1024",
)

if not os.path.exists("./Output"):
    os.makedirs("./Output")

image_bytes = base64.b64decode(img.data[0].b64_json)
with open("./Output/Bear.png", "wb") as f:
    f.write(image_bytes)
