from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
# This line enables Pydantic to accept arguments using *args or attribute names instead of just field names.

    id: int
    name: str | None
    email: str


class EntryCreate(BaseModel):
    content: str


class EntryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    created_at: datetime = Field(serialization_alias="createdAt")
    compound_score: float = Field(serialization_alias="compoundScore")


class SentimentRequest(BaseModel):
    text: str = ""


class SentimentResponse(BaseModel):
    neg: float
    neu: float
    pos: float
    compound: float
