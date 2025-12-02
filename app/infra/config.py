from __future__ import annotations
from pydantic import  validator, AnyHttpUrl, PostgresDsn
from pydantic_settings import BaseSettings
from typing import Optional, Any, Union, List, Literal

class Settings(BaseSettings):
    
    API_V1_STR: str = "/api/v1"
    # SECRET_KEY: str = secrets.token_urlsafe(32)
    # BACKEND_CORS_ORIGINS is a JSON-formatted list of origins
    # e.g: '["httlhost", "http://localhost:4200", "http://localhost:3000", \
    # "http://localhost:8080", "http://local.dockertoolbox.tiangolo.com"]'
    
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    PROJECT_NAME: str 
    ENV: Literal["local", "production"] 
    OPENAI_API_KEY: str

    POSTGRES_SERVER: str 
    POSTGRES_USER: str 
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str 
    DATABASE_URI: Optional[PostgresDsn] = None
    DB_ECHO_LOG: bool = False

    JWT_KEY_PASSWORD: str = "a1H4evK%E2O&"

    @validator("DATABASE_URI", pre=True)
    def assemble_db_connection(cls, v: str | None, values: dict[str, Any]) -> Any:
        if isinstance(v, str):
            return v
        dsn = PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=values.get("POSTGRES_USER"),
            password=values.get("POSTGRES_PASSWORD"),
            host=values.get("POSTGRES_SERVER"),
            path=f"{values.get('POSTGRES_DB') or ''}",
        )
        print(dsn)
        return str(dsn)

    class Config:
        case_sensitive = True
        env_nested_delimiter = "__"
        env_file = ".env"

settings = Settings()