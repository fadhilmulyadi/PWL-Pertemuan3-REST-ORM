from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
from schemas import ItemResponse, ItemCreate
import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tugas Individu Web 2")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/items/", response_model=list[ItemResponse])
def get_items(db:Session = Depends(get_db)):
    return db.query(models.Item).all()

@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id:int, db:Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item nya sold out bang")
    return item

@app.post("/items/", response_model=ItemResponse)
def create_item(item:ItemCreate, db:Session = Depends(get_db)):
    new_item = models.Item(
        name=item.name,
        price=item.price
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item
