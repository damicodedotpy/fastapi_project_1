from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config import app_config

connection_engine = create_engine(app_config.DB_URL, echo=False)

db_session_maker = sessionmaker(bind=connection_engine, autocommit=False)
