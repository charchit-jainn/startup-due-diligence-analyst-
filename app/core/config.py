from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from the .env file.
    """

    app_name: str = "Startup Due Diligence AI"
    app_version: str = "1.0.0"
    debug: bool = True

    gemini_api_key: str

    upload_dir: str = "data/uploads"
    vector_db_path: str = "data/vector_db"

    embedding_model: str = "BAAI/bge-small-en-v1.5"

    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()