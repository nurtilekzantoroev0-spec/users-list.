from fastapi import FastAPI, HTTPException
from sqlalchemy import Column, Integer, String
from sqlalchemy import create_engine, Column, Integer, String, select
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./books.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
class Base(DeclarativeBase):
    pass

class Person (Base):
    __tablename__ = "book"  # нижний регистр
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    
SessionLocal = sessionmaker(autoflush=False, bind=engine)