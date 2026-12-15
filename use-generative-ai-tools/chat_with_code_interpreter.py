from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
import os

load_dotenv()

resource_endpoint = os.getenv("RESOURCE_ENDPOINT")
deployment_name = "gpt-4.1-mini"
token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

client = OpenAI(
    base_url=resource_endpoint,
    api_key=token_provider
)

# Get response using the code_interpreter tool
response = client.responses.create(
    model=deployment_name,
    instructions="You are an AI assistant that provides information. Use the python tool to run code for math problems.",
    input="What is the square root of 16?",
    tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
    tool_choice="required",  # oblige le modèle à utiliser l'outil
)

for item in response.output:
    if item.type == "code_interpreter_call":
        print("Code exécuté :", item.code)

print(response.output_text)