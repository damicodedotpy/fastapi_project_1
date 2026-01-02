from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from db import db_session_maker


def get_db():
    db = db_session_maker()
    
    try:
        yield db
    finally:
        db.close()
        

db_dependency = Annotated[Session, Depends(get_db)]