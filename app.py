# app.py
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.posts import router as posts_router

app = FastAPI(
    title = "部落格文章 API",
    description = "這是一個使用 FastAPI 建立的部落格文章 API 範例。",
    version = "1.0.0",
    terms_of_service="http://localhost:5000"
)

# CORS：視需求收斂 allow_origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(posts_router)

# class Post(BaseModel):
#     # 支援 ORM 模式
#     model_config = ConfigDict(from_attributes=True)  
    
#     id: int
#     slug: str
#     title: str
#     author: str
#     content: str

# -----------------------------
# 路由：帶 response_model，強制輸出型態/結構
# -----------------------------


# @app.get("/")
# def root():
#     return {"title": "Hello World"}

# @app.get("/api/posts/{slug}")
# def get_post(slug: str):
#     for post in posts:
#         if post["slug"] == slug:
#             return post
#     return {"error": "Post not found"}
# @app.get("/api/posts", response_model=List[Post])
# def list_posts():
#     return posts

# @app.get("/api/posts/{slug}", response_model=Post)
# def get_post(slug: str):
#     for post in posts:
#         if post["slug"] == slug:
#             return post
#     return {"error": "Post not found"}



if __name__ == "__main__":
    uvicorn.run("app:app", port=5000, reload=True)