from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .config import settings
db_url=settings.DATABASE_URL
engine=create_engine(db_url)
SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()