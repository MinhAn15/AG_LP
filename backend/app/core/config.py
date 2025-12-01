import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AG_LP Thesis Project"
    API_V1_STR: str = "/api/v1"
    
    # Mock Mode
    USE_MOCK_DB: bool = True
    
    # Neo4j (Optional if using mock)
    NEO4J_URI: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USER: str = os.getenv("NEO4J_USER", "neo4j")
    NEO4J_PASSWORD: str = os.getenv("NEO4J_PASSWORD", "password")

    class Config:
        case_sensitive = True

settings = Settings()
