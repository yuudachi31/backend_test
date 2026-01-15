from sqlalchemy import create_engine
from sqlalchemy.orm import Session

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

def get_db():
    """取得資料庫連線的生成器函數"""
    with Session(engine) as session:
        try:
            yield session
    # yield類似js的async/await，使⽤yield session回覆資料庫連線之後，get_db()函數不會停
    # ⽌，⽽是等待API函數執⾏結束(通常是response送出的時候)，控制權交回get_db執⾏
    # finally裏的session.close()關閉資料庫連線
        finally:
            session.close()