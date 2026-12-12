from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Invoice App"
    debug: bool = False

    class Config:
        env_file = ".env"
