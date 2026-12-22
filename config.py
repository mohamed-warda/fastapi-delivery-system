from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    POSTGRES_SERVER: str
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    REDIS_PORT:str
    REDIS_HOST:str

    model_config = SettingsConfigDict(
        env_file="./.env",
        env_ignore_empty=False,
        extra="ignore",
    )

    @property
    def POSTGRES_URL(self):
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


class SecuritySettings(BaseSettings):
    JWT_SECRET: str
    JWT_EXPIRE_IN_HOURS: int
    JWT_ALGORITHM: str

    model_config = SettingsConfigDict(
        env_file="./.env",
        env_ignore_empty=False,
        extra="ignore",
    )


settings = DatabaseSettings()
security_settings =SecuritySettings()

