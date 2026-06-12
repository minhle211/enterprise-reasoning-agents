import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

class Config:
    PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
    MODEL_DEPLOYMENT = os.getenv("AZURE_AI_MODEL_DEPLOYMENT", "gpt-4o")
    
    MOCK_WORK_IQ = os.getenv("MOCK_WORK_IQ_PATH", "data/work_signals.json")
    MOCK_FABRIC_IQ = os.getenv("MOCK_FABRIC_IQ_PATH", "data/semantic_seed.json")

def get_project_client() -> AIProjectClient:
    """
    Initializes connection to Microsoft Azure Foundry project.
    Utilizes DefaultAzureCredential for seamless transitions to Hosted Agents.
    """
    if not Config.PROJECT_ENDPOINT:
        raise ValueError("Critical Error: AZURE_AI_PROJECT_ENDPOINT is not set in environment.")
    
    return AIProjectClient.from_connection_string(
        connection_string=Config.PROJECT_ENDPOINT,
        credential=DefaultAzureCredential()
    )