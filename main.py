from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]


class ProductUpdate(BaseModel):
    code: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    price: int = Field(..., gt=0)
    stock: int = Field(..., ge=0)


@app.put("/products/{product_id}")
def update_product(product_id: int, new_product: ProductUpdate):

    found = False

    for product in products:
        if product["id"] == product_id:
            found = product
            break

    if not found:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    for product in products:
        if product["id"] != product_id:
            if product["code"] == new_product.code:
                raise HTTPException(
                    status_code=400,
                    detail="Product code already exists"
                )

    found.update(new_product.model_dump())

    return {
        "message": "Cập nhật sản phẩm thành công",
        "data": found
    }