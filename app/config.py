from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "FX Rate Service"
    api_base_url: str = "https://api.frankfurter.app"
    port: int = 8000
    cache_ttl: int = 3600  # 1 hour
    max_retries: int = 3
    retry_delay: float = 1.0
    fallback_data_path: str = "data/sample_fx.json"
    
    class Config:
        env_file = ".env"


settings = Settings()
