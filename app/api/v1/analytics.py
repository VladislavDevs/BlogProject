from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.analytics.reports import generate_posts_activity_chart

router = APIRouter()

@router.get("/posts_activity")
def get_posts_activity(db: Session = Depends(get_db)):
    image_bytes = generate_posts_activity_chart(db)
    return StreamingResponse(image_bytes, media_type="image/png")