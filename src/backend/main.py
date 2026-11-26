from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from database import engine,get_db
from models import Base,Item
from schemas import ItemCreate,ItemResponse

#Create database tables
Base.metadata.create_all(bind=engine)


app=FastAPI()


@app.get("/")
def home():
    return{
        "message":"FIX it API is running"
    }

@app.post("/items",response_model=ItemResponse)
def create_item(
    item:ItemCreate,
    db:Session = Depends(get_db)
):
    new_item = Item(
        item_name= item.item_name,
        problem=item.problem,
        priority=item.priority,
        status = item.status
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item


























import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DATABASE_PATH = Path(__file__).with_name("items.db")

app = FastAPI(title="Fix It Later API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ItemInput(BaseModel):
    item_name: str = Field(min_length=1, max_length=120)
    problem: str = Field(min_length=1, max_length=1000)
    priority: Literal["Low", "Medium", "High"] = "Low"
    status: Literal["Pending", "Fixed"] = "Pending"


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    with closing(get_connection()) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_name TEXT NOT NULL,
                problem TEXT NOT NULL,
                priority TEXT NOT NULL CHECK (priority IN ('Low', 'Medium', 'High')),
                status TEXT NOT NULL CHECK (status IN ('Pending', 'Fixed'))
            )
            """
        )
        connection.commit()


@app.on_event("startup")
def on_startup() -> None:
    initialize_database()


@app.get("/items")
def get_items() -> list[dict]:
    with closing(get_connection()) as connection:
        rows = connection.execute(
            "SELECT id, item_name, problem, priority, status FROM items ORDER BY id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


@app.post("/items", status_code=201)
def create_item(item: ItemInput) -> dict:
    with closing(get_connection()) as connection:
        cursor = connection.execute(
            """
            INSERT INTO items (item_name, problem, priority, status)
            VALUES (?, ?, ?, ?)
            """,
            (item.item_name.strip(), item.problem.strip(), item.priority, item.status),
        )
        connection.commit()
        row = connection.execute(
            "SELECT id, item_name, problem, priority, status FROM items WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=500, detail="Could not retrieve the created item")
    return dict(row)

