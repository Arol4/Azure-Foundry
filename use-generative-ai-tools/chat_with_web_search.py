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

# Get response using the web_search tool
response = client.responses.create(
    model=deployment_name,
    instructions="You are an AI assistant that provides information.",
    input="As-tu accès à internet? Si oui, donne-moi un résumé des dernières actus tech de la semaine.",
    tools=[{"type": "web_search"}]
)

print(response.output_text)