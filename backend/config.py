from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Anthropic
    anthropic_api_key: str = ""

    # Regulations.gov
    regulations_gov_api_key: str = ""

    # Neo4j
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = ""  # set NEO4J_PASSWORD in env; empty = no auth

    # CORS: comma-separated list of allowed origins
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    # Federal Register
    federal_register_base_url: str = "https://www.federalregister.gov/api/v1"

    # Processing
    embedding_model: str = "all-MiniLM-L6-v2"
    near_duplicate_threshold: float = 0.92
    campaign_threshold: float = 0.85
    campaign_min_organized: int = 50
    campaign_min_coordinated: int = 10

    # Claude
    claude_model: str = "claude-sonnet-4-20250514"

    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-4o"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
