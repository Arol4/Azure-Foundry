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

# Create vector store and upload a file
vector_store = client.vector_stores.create(name="policy-docs")
client.vector_stores.files.upload_and_poll(
    vector_store_id=vector_store.id,
    file=open("./policies/politique_sauvegarde_camtech.pdf", "rb")
)

# Get response using the file_search tool
response = client.responses.create(
    model=deployment_name,
    instructions="You are an AI assistant that provides information from HR policy documents.",
    input="Chez Camtech, quelle est la frequence de sauvegarde des archives et leur duree de conservation?",
    tools=[{
        "type": "file_search",
        "vector_store_ids": [vector_store.id]
    }],
    include=["file_search_call.results"]
)
print(response.output_text)