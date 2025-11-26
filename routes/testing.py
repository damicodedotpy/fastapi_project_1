from fastapi import APIRouter

router = APIRouter(prefix='/testing')


@router.get('/')
def testing():
    return "Hello world"