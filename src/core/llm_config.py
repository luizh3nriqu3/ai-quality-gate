from langchain_openai import AzureChatOpenAI
from src.core.settings import settings

llm_4_1_mini = AzureChatOpenAI(
    api_version=settings.azure_api_version,
    azure_endpoint=settings.azure_endpoint,
    api_key=settings.azure_api_key,
    azure_deployment="gpt-4.1-mini",
    temperature=0
)

