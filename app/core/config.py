from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Local Availability API"
    app_env: str = "local"

    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = 'local_availability'
    db_user: str = 'local_user'
    db_password: str = 'local_password'

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()