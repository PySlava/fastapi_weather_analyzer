from pydantic_settings import SettingsConfigDict, BaseSettings
from sqlalchemy.engine import URL
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class SettingsDatabase(BaseSettings):
    DB_USER: str
    DB_PASS: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    CELERY_BROKER_URL: str
    CELERY_BACKEND_URL: str

    @property
    def database_url_async(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    #     return str(URL.create(
    #         drivername="postgresql+asyncpg",
    #         username=self.DB_USER,
    #         password=self.DB_PASS,
    #         host=self.DB_HOST,
    #         port=self.DB_PORT,
    #         database=self.DB_NAME,
    #     ))

    @property
    def database_url_sync(self):
        return f"postgresql+psycopg2://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    #     return str(URL.create(
    #         drivername="postgresql+psycopg2",
    #         username=self.DB_USER,
    #         password=self.DB_PASS,
    #         host=self.DB_HOST,
    #         port=self.DB_PORT,
    #         database=self.DB_NAME,
    #     ))
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = SettingsDatabase()
