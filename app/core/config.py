from pydantic_settings import BaseSettings
from pydantic import Field


class AppConfig(BaseSettings):
    # Application
    app_name: str = "Code Intelligence Platform"
    environment: str = Field(default="development")

    # Paths
    project_root: str = Field(default=".")
    data_dir: str = Field(default="./data")

    # Logging
    log_level: str = Field(default="INFO")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


config = AppConfig()
