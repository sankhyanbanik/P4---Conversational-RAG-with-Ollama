from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Settings(BaseSettings):

    # Embedding
    EMBEDDING_MODEL: str

    # Vector DB
    VECTOR_DB_PATH: str
    COLLECTION_NAME: str = "default"

    # Chunking
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    # Retrieval
    TOP_K: int

    # LLM
    LLM_MODEL: str
    LLM_PROVIDER: str
    OPENAI_API_KEY: str | None = None  # optional, safe

    model_config = SettingsConfigDict(env_file=os.path.join(os.path.dirname(__file__), "../../.env"))


settings = Settings()