from pydantic import BaseModel

class ItemCreate(BaseModel):
    name:str
    price:int

class ItemResponse(BaseModel):
    id:int
    name:str
    price:int

    class Config:
        from_attributes = True
