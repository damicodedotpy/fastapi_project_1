from pydantic import Field, validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = Field(min_length=5)
    DB_URL: str
    ALGORITHM: str
    PORT: int

    @validator('DB_URL')
    def validate_db_url(cls, value):
        if not str(value).startswith('postgresql+psycopg2'):
            raise ValueError(
                'La URL de la base de datos no es valida o no es de PostgreSQL')
        return value

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'
        case_sensitive = False


app_config = Settings()
