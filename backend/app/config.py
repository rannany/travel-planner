from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    postgres_user: str = "travel_planner"
    postgres_password: str = "changeme"
    postgres_db: str = "travel_planner"
    postgres_host: str = "postgres"
    postgres_port: int = 5432

    google_api_key: str = ""

    backend_host: str = "0.0.0.0"
    backend_port: int = 8000

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
