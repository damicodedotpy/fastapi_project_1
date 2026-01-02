from sqlalchemy import Column, String, Integer

from extensions import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone_number = Column(String)
    hashed_password = Column(String, nullable=False)
    role = Column(String)