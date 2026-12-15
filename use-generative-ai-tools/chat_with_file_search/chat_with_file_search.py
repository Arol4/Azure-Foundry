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

# Create vector store if it doesn't exist
vs_exist = False
for store in client.vector_stores.list():
    if store.name == "policy-docs":
        vector_store = store
        vs_exist = True
        print(f"Vector store '{vector_store.name}' already exists.")
        break
if not vs_exist:
    vector_store = client.vector_stores.create(name="policy-docs")
    print(f"Vector store '{vector_store.name}' created.")

# Upload file to vector store if it doesn't exist
f_exist = False
for file in client.vector_stores.files.list(vector_store.id):
    metadata = client.files.retrieve(file.id)
    if metadata.filename == "politique_sauvegarde_camtech.pdf":
        f_exist = True
        print(f"File '{metadata.filename}' already exists in vector store '{vector_store.name}'.")
        break
if not f_exist:
    client.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store.id,
        file=open("./policies/politique_sauvegarde_camtech.pdf", "rb")
    )
    print(f"File 'politique_sauvegarde_camtech.pdf' uploaded to vector store '{vector_store.name}'.")

print("--- Querying the vector store for information ---\n")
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