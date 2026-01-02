from passlib.context import CryptContext
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
render_templates = Jinja2Templates(directory='templates')
password_content = CryptContext(schemes=['bcrypt'], deprecated='auto')

