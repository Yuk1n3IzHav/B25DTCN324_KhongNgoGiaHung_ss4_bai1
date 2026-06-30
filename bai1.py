# Bởi khi gọi GET /products/1 mà endpoint lại được khai báo 
#   /products/product_id, do không tìm thấy nên trả về lỗi 404
# Vì /products/product_id là đường dẫn tĩnh (static parameter) 
#   và path parameter phải nằm trong {}

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000},
]


@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"message": "Không tìm thấy sản phẩm"}
