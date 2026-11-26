from sqlalchemy import Column, Integer,String
from database import Base
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer,primary_key=True,index=True)
    item_name = Column(String,nullable=False)
    problem = Column(String,nullable=False)
    priority=Column(String,nullable=False)
    status = Column(String, nullable=False)

