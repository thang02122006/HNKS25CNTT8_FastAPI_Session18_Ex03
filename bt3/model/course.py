from sqlalchemy import Column, Integer, String
from database.base import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False)