from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = 'postgresql://postgres:3698@localhost:5432/n74lesson1'

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    try:
        session = SessionLocal()
        yield session
    finally:
        session.close()
        
        