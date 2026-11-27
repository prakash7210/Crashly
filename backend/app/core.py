from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote_plus
from jose import JWTError, jwt
from pwdlib import PasswordHash
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    mysql_host: str = "localhost"
    mysql_port: int = 3306
    mysql_database: str = "cashly"
    mysql_user: str = "root"
    mysql_password: str | None = None
    database_url_override: str | None = Field(default=None, validation_alias="DATABASE_URL")
    jwt_secret: str
    frontend_origin: str = "http://localhost:5173"
    financial_intelligence_url: str = "http://127.0.0.1:8001"
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        extra="ignore",
    )

    @property
    def database_url(self) -> str:
        """Build a safe local MySQL URL from the simple .env fields."""
        if self.mysql_password is None:
            if self.database_url_override:
                return self.database_url_override
            raise ValueError("Add MYSQL_PASSWORD to the project .env file.")
        return (
            f"mysql+pymysql://{quote_plus(self.mysql_user)}:{quote_plus(self.mysql_password)}"
            f"@{self.mysql_host}:{self.mysql_port}/{quote_plus(self.mysql_database)}?charset=utf8mb4"
        )

settings = Settings()
password_hash = PasswordHash.recommended()
ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    return password_hash.verify(password, hashed)


def create_token(user_id: int) -> str:
    expires = datetime.now(timezone.utc) + timedelta(hours=12)
    return jwt.encode({"sub": str(user_id), "exp": expires}, settings.jwt_secret, algorithm=ALGORITHM)


def read_token(token: str) -> int:
    try:
        return int(jwt.decode(token, settings.jwt_secret, algorithms=[ALGORITHM])["sub"])
    except (JWTError, KeyError, ValueError):
        raise ValueError("Invalid or expired session")
