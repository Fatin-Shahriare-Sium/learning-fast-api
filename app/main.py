from fastapi import FastAPI
from . database import engine
from app.models import Base
from . routers import article,user,auth

app = FastAPI()
# Base.metadata.create_all(bind=engine) when using alembic for migration we comment this line and add target_metadata in env.py file
app.include_router(article.router)
app.include_router(user.router)
app.include_router(auth.router)

# venv\Scripts\activate
# pip install SQLAlchemy psycopg2
@app.get("/")
def read_root():
    return {"Allah is Almighty,He is the creator of everything"}

