from fastapi import Request, APIRouter, HTTPException

from models.User import User
from models.Token import TokenSchema
from dependencies import db_dependency
from extensions import render_templates
from validations.User import UserSchema
from validations.Login import LoginSchemma
from utils import hash_password, validate_user, create_token


router = APIRouter(prefix='/auth')


@router.get('/register', name='register')
def register_user_form(request: Request):
    """
    Render the user registration form.

    This endpoint serves the registration page where new users can create an account.
    It returns an HTML template with the registration form.

    Args:
        request (Request): The incoming HTTP request object containing request metadata.

    Returns:
        TemplateResponse: An HTML template response rendering the 'register.html' page
                        with the request context.

    Note:
        # This endpoint handles GET requests to display the registration form.
        # It does not process form submissions - that should be handled by a separate POST endpoint.
    """
    page_title = 'TodoApp - Register Page'
    return render_templates.TemplateResponse('register.html', {'request': request, 'page_title': page_title})


@router.post('/create_user')
async def create_user(db: db_dependency, user_data: UserSchema):
    """
    Create a new user in the database.
    This endpoint creates a new user with the provided information, hashes the password
    for security, and stores it in the database.
    Args:
        db (db_dependency): Database session dependency for performing database operations.
        user_data (UserSchema): User data containing name, last_name, email, phone_number,
                            password, and role information.
    Returns:
        dict: A dictionary with a success message indicating the user was created successfully.
            Example: {"message": "Usuario creado exitosamente"}
    Raises:
        HTTPException: May raise exceptions related to database constraints (e.g., duplicate email)
                    or validation errors from the UserSchema.
    Example:
        POST /create_user
        Body: {
            "name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "phone_number": "1234567890",
            "password": "securepassword123",
            "role": "user"
        }
    """
    new_user = User(
        name=user_data.name,
        last_name=user_data.last_name,
        email=user_data.email,
        phone_number=user_data.phone_number,
        hashed_password=hash_password(user_data.password),
        role=user_data.role
    )

    db.add(new_user)
    db.commit()

    return {"message": "Usuario creado exitosamente"}


@router.get('/login', name='login')
async def login_user_form(request: Request):
    page_title = 'TodoApp - Login Page'
    return render_templates.TemplateResponse('login.html', {'request': request, 'page_title': page_title})


@router.post('/login', response_model=TokenSchema)
async def login_user(data: LoginSchemma, db: db_dependency):
    try:
        user = validate_user(email=data.email, password=data.password, db=db)
        token = create_token(
            id=user.id,
            name=user.name,
            last_name=user.last_name,
            email=user.email,
            role=user.role
        )
        return {'access_token': token, 'token_type': 'bearer'}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
