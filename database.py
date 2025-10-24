from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

dbURL = "postgresql://postgres:123@localhost:5432/fastapi_db"
engine  = create_engine(dbURL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False , bind=engine)