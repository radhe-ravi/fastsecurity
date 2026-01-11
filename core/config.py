from pydantic_settings import BaseSettings, SettingsConfigDict


class Configurations(BaseSettings):
    db_url: str
    secret_key: str
    secret_salt: str
    jwt_secret: str
    jwt_algorithm: str
    refresh_token_age: int
    redis_url: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Configurations()
