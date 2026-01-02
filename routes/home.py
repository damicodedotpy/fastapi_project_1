from fastapi import APIRouter, Request

from extensions import render_templates


router = APIRouter(prefix='/home')

@router.get('/', name='home')
async def home_page(request: Request):
    return render_templates.TemplateResponse('home.html', {'request': request})