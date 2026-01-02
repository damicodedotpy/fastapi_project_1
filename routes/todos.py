from fastapi import Request, APIRouter

from extensions import render_templates
from dependencies import db_dependency


router = APIRouter(prefix='/todos')


@router.get('/todos-main')
async def todos_main_page(request: Request):
    return render_templates.TemplateResponse('todos.html', {'request': request})

@router.post('/create-todo')
async def create_todo():
    
    pass