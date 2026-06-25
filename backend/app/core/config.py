from pydantic import BaseSettings


class Settings(BaseSettings):
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    mysql_user: str = "appuser"
    mysql_password: str = "apppassword"
    mysql_host: str = "mysql"
    mysql_port: int = 3306
    mysql_db: str = "webapp"

    jwt_secret: str = "replace-with-secure-secret"
    jwt_algorithm: str = "HS256"
    access_token_expires_minutes: int = 30

    openai_api_key: str = ""

    @property
    def database_url(self) -> str:
        return (
            f"mysql+pymysql://{self.mysql_user}:"
            f"{self.mysql_password}@{self.mysql_host}:"
            f"{self.mysql_port}/{self.mysql_db}?charset=utf8mb4"
        )

    class Config:
        env_file = ".env"


settings = Settings()
