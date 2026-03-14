from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from itertools import islice

from products import sample_products as products

class Product(BaseModel):
    product_id: int
    name: str
    category: str
    price: float

app = FastAPI()

products = [Product.model_validate(i) for i in products]

@app.get("/product/{product_id}")
def get_user(product_id:int):
    try:
        return next(i for i in products if i.product_id==product_id)
    except StopIteration:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="product not found")

@app.get("/products/search")
def search_user(keyword:str, category:str=None, limit:int=10):
    return [*islice((i for i in products if keyword in i.name and (not category or category==i.category)), limit)]