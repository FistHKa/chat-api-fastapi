from datetime import datetime
from pydantic import BaseModel, Field, field_validator, ConfigDict

from app.schemas.messages import MessageOut


class ChatCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

    @field_validator("title")
    @classmethod
    def title_strip(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Title must not be empty")
        return v


class ChatOut(BaseModel):
    id: int
    title: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ChatWithMessageOut(BaseModel):
    chat: ChatOut
    messages: list[MessageOut]
