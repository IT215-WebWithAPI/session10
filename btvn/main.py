# --- DANH SÁCH LỖI LOGIC TRONG CODE CŨ ---
# 1. LỖI: Thiếu lệnh xác thực lưu dữ liệu (db.commit())
#    HẬU QUẢ: Dữ liệu chỉ nằm trong session tạm, không được ghi vĩnh viễn vào MySQL.
#    KHẮC PHỤC: Thêm db.commit() sau lệnh db.add(new_product).

# 2. LỖI: Không giải phóng/đóng Session (db.close())
#    HẬU QUẢ: Kết nối (connection) bị treo, gây rò rỉ bộ nhớ và làm cạn kiệt connection pool.
#    KHẮC PHỤC: Sử dụng khối try...finally để đảm bảo db.close() luôn chạy.

# 3. LỖI: Sai trạng thái HTTP (trả về 200 OK thay vì 201 Created)
#    HẬU QUẢ: API không tuân thủ chuẩn RESTful, gây nhầm lẫn cho phía Client.
#    KHẮC PHỤC: Thêm status_code=status.HTTP_201_CREATED vào decorator @app.post.

# 4. LỖI: Thiếu cơ chế hoàn tác khi có lỗi (db.rollback())
#    HẬU QUẢ: Nếu Database bị lỗi giữa chừng, dữ liệu có thể bị ghi sai hoặc treo transaction.
#    KHẮC PHỤC: Thêm db.rollback() trong khối except Exception để đảm bảo tính an toàn.

# --- ĐOẠN CODE ĐÃ KHẮC PHỤC CÁC LỖI TRÊN ---

from fastapi import FastAPI, status, HTTPException
# ... (các import khác)

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    db = SessionLocal()
    try:
        new_product = ProductModel(**product.model_dump())
        db.add(new_product)
        db.commit()         # Đã khắc phục lỗi 1: Xác nhận lưu vào DB
        db.refresh(new_product)
        return {"message": "Product created successfully", "data": new_product}
    except Exception as e:
        db.rollback()       # Đã khắc phục lỗi 4: Hoàn tác khi có lỗi
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        db.close()          # Đã khắc phục lỗi 2: Luôn giải phóng kết nối