from pydantic import BaseModel
class ItemCreate(BaseModel):
    item_name:str
    problem:str
    priority:str
    status:str
class ItemResponse(BaseModel):
    id:int
    item_name:str
    problem:str
    priority:str
    status:str

    class Config:
        orm_mode=True