from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    azure_api_key: str = Field(alias="AZURE_API_KEY")
    azure_endpoint: str = Field(alias="AZURE_ENDPOINT")
    azure_api_version: str = Field(alias="AZURE_API_VERSION")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
settings = Settings()