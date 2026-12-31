from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from moody.database import get_db
from moody.dependencies import get_current_user
from moody.models import Entry, User
from moody.schemas import EntryCreate, EntryRead

router = APIRouter(prefix="/api/entries", tags=["entries"])
sentiment_analyzer = SentimentIntensityAnalyzer()

@router.get("/me",response_model=list[EntryRead])
def get_user_entires(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> list[Entry]:
    statement = (
        select(Entry).where(Entry.user_id == user.id).order_by(Entry.created_at.desc())
    )
    return list(db.scalars(statement).all())

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_entry(
    payload: EntryCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, str]:
    scores = sentiment_analyzer.polarity_scores(payload.content)
    entry = Entry(
        user_id=user.id,
        content=payload.content,
        created_at=datetime.now(timezone.utc),
        compound_score=scores["compound"],
    )
    db.add(entry)
    db.commit()

    return {"message": "Entry created successfully"}

@router.delete("/{entry_id}")
def delete_entry(
    entry_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, str]:
    entry = db.get(Entry, entry_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Entry not found")
    if entry.user_id != user.id:
        raise HTTPException(status_code=403, detail="Not your entry")

    db.delete(entry)
    db.commit()
    return {"message": "Entry deleted successfully"}
    
    