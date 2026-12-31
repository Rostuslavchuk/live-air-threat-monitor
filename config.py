from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    RABBITMQ_USER: str
    RABBITMQ_PASS: str
    RABBITMQ_CONNECTION: str

    POSTGRES_USR: str
    POSTGRES_PWD: str
    POSTGRES_DB: str

    POSTGRES_CONNECTION_SYNC: str
    POSTGRES_CONNECTION_ASYNC: str

    REDIS_CONNECTION: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
