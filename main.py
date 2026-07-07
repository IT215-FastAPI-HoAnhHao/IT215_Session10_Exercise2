""" 
STT | Phương thức truy vấn hiện tại |   Tình huống gây lỗi (Edge Case)                  | Phương thức thay thế an toàn hơn
-------------------------------------------------------------------------------------------------------------------------------------------------
1   | .one()                        |   Truy vấn với order_id không tồn tại trong       | Sử dụng .first() hoặc .get() kết hợp với 
    |                               |   database (ví dụ: 999). Phương thức này sẽ ném   | kiểm tra None để trả về phản hồi 404 tùy chỉnh.
    |                               |   ra ngoại lệ NoResultFound, gây crash hệ thống   |
    |                               |   và trả về lỗi 500.                              |
"""

from fastapi import FastAPI, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/ecommerce_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class OrderModel(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    customer_name = Column(String(100))
    total_price = Column(Integer)


app = FastAPI()


@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    db = SessionLocal()
    # Đoạn logic lấy dữ liệu
    try:
        order = db.query(OrderModel).filter(OrderModel.id == order_id).first()
        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with ID {order_id} not found"
            )
        return {"id": order.id, "customer": order.customer_name}
    finally:
        db.close()