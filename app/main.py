from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.api.v1 import auth, posts, analytics

import app.models.user
import app.models.post
import app.models.comment
import app.models.history

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog API")

app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(posts.router, prefix="/api/v1/posts", tags=["posts"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Blog API. Go to /docs"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)