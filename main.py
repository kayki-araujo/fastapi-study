from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    id: int
    name: str


items: list[Item] = [
    Item(id=0, name="The Matrix"),
    Item(id=1, name="Inception"),
    Item(id=2, name="The Lord of the Rings: The Fellowship of the Ring"),
    Item(id=3, name="Interstellar"),
    Item(id=4, name="Jurassic Park"),
    Item(id=5, name="Back to the Future"),
]


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/items", response_model=list[Item])
def get_items() -> list[Item]:
    return items


@app.get("/item/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    return {"error": "Item not found"}


@app.post("/item")
def create_item(name: str):
    new_item = Item(id=len(items), name=name)
    items.append(new_item)
    return new_item
