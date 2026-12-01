from pathlib import Path
from typing import Literal

from fastapi import Query
from fastapi.responses import FileResponse
from fastapi_offline import FastAPIOffline

app = FastAPIOffline(title="Веломастерская «Крути педали»", redoc_url=None)
prices = {
    "tent": 600,
    "sleeping_bag": 300,
    "backpack": 400,
}
names = {
    "tent": "Палатка 3-местная",
    "sleeping_bag": "Спальный мешок",
    "backpack": "Рюкзак 70 л",
}


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.get("/api/price", summary="Рассчитать стоимость проката")
def calculate_price(
    item: Literal["tent", "sleeping_bag", "backpack"],
    quantity: int = Query(1, ge=1, le=20),
):
    unit_price = prices[item]
    return {
        "item": item,
        "name": names[item],
        "quantity": quantity,
        "unit_price": unit_price,
        "total": unit_price * quantity,
    }