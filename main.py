from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Product Management API - Fix Duplicate Code")

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

# Thêm status_code=201 chuẩn định dạng HTTP khi tạo mới thành công
@app.post("/products", status_code=status.HTTP_201_CREATED, tags=["products"])
def create_product(product: ProductCreate):
    
    # BƯỚC 1: Duyệt qua kho dữ liệu cũ để kiểm tra trùng mã sản phẩm (code)
    for p in products:
        if p["code"] == product.code:
            # Nếu tìm thấy mã trùng, lập tức chặn lại và ném ra lỗi 400 Bad Request
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail=f"Mã sản phẩm '{product.code}' đã tồn tại trong hệ thống!"
            )
            
    # BƯỚC 2: Nếu vòng lặp trên chạy xong mà không bị chặn (nghĩa là mã code chưa tồn tại)
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    
    products.append(new_product)
    
    return {
        "message": "Create product successfully",
        "data": new_product
    }