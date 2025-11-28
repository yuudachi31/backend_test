import uvicorn
from fastapi import FastAPI
from posts import posts

app = FastAPI()


@app.get("/")
def root():
    return {"title": "Hello World"}

@app.get("/api/posts/{slug}")
def get_post(slug: str):
    for post in posts:
        if post["slug"] == slug:
            return post
    return {"error": "Post not found"}

if __name__ == "__main__":
    uvicorn.run("app:app", port=5000, reload=True)