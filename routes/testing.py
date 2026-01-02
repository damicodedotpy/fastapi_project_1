from fastapi import APIRouter, Depends, Request
from fastapi import Form

from models.User import User
from validations.User import UserSchema
from utils import hash_password
from dependencies import db_dependency
from extensions import render_templates

router = APIRouter(prefix='/testing')


@router.get('/')
def testing():
    return "Hello world"




