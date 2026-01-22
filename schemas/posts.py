from pydantic import BaseModel, ConfigDict

class PostResponse(BaseModel):
    # 支援 ORM 模式
    #pydantic 預設是處理字典型別的資料，但資料庫取出的是"物件"，因此需要設定 from_attributes=True，才能讓 Pydantic 正確地從物件屬性讀取資料
    model_config = ConfigDict(from_attributes=True)  

    id: int
    slug: str
    title: str
    author: str
    content: str