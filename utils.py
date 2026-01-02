from datetime import timedelta, datetime

from passlib.context import CryptContext
from jose import jwt


from models.User import User
from config import app_config
from extensions import password_content
from dependencies import db_dependency, db_session_maker


def hash_password(password: str):
    hashed_password = password_content.hash(password)
    return hashed_password


def validate_user(email: str, password: str, db):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise ValueError('Usuario no encontrado')
    if not password_content.verify(password, user.hashed_password):
        raise ValueError('Contraseña no valida o incorrecta')
    return user


def create_token(id: str, name: str, last_name: str, email: str, role: str, exp_date: timedelta = None):
    payload = {
        'id': id,
        'name': name,
        'last_name': last_name,
        'email': email,
        'role': role
    }

    if exp_date:
        token_expiration = datetime.utcnow() + exp_date
        payload.update({'exp': token_expiration})
    else:
        token_expiration = datetime.utcnow() + timedelta(minutes=30)
        payload.update({'exp': token_expiration})

    token = jwt.encode(payload, app_config.SECRET_KEY, algorithm=app_config.ALGORITHM)
    return token
