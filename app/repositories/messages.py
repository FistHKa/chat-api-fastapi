from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.message import Message


def create_message(db: Session, chat_id: int, text: str) -> Message:
    msg = Message(chat_id=chat_id, text=text)
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_last_messages(db: Session, chat_id: int, limit: int) -> list[Message]:
    stmt = (
        select(Message)
        .where(Message.chat_id == chat_id)
        .order_by(Message.created_at.desc(), Message.id.desc())
        .limit(limit)
    )
    rows = list(db.execute(stmt).scalars())
    rows.reverse()
    return rows
