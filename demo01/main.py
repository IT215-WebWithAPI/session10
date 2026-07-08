from fastapi import FastAPI, Depends, HTTPException
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy import text


app = FastAPI(
    title="Kết nối mySQL"
)

Base.metadata.create_all(bind = engine)

@app.get("/test")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "connect": "Thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Không thể kết nối! {str(e)}")