from fastapi import FastAPI,Depends,HTTPException,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.article_schema import ArticleReq
from ..models import *
from ..oauth2 import get_current_user
router=APIRouter()
@router.post("/article/create")
def create_article(article:ArticleReq,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    new_article=Article(
        name=article.title,    
        author=article.author
    )
    db.add(new_article)
    db.commit()
    db.refresh(new_article)
    return {
        "added":new_article
    }
@router.get("/article")
def get_all_article(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    all_articles=db.query(Article).all()
    return{
        "articles":all_articles
    }
@router.get("/article/{id}")
def get_article_by_id(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    articlex = db.query(Article).filter(Article.id == id).first()

    if not articlex:
        raise HTTPException(status_code=404, detail="Article not found")

    return {
        "article": articlex
    }

@router.put("/article/update/{id}")
def update_article(id: int, article: ArticleReq, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    article_to_update = db.query(Article).filter(Article.id == id).first()

    if not article_to_update:
        raise HTTPException(status_code=404, detail="Article not found")

    article_to_update.name = article.title
    article_to_update.author = article.author

    db.commit()
    db.refresh(article_to_update)

    return {
        "updated_article": article_to_update
    }
