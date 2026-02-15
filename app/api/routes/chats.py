import logging

from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.schemas.messages import MessageCreate, MessageOut
from app.schemas.chats import ChatCreate, ChatOut, ChatWithMessageOut
from app.repositories import messages as messages_repo
from app.repositories import chats as chats_repo
from app.core.deps import get_db

logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/chats",
    tags=["chats"],
)


@router.post(
    "/",
    response_model=ChatOut,
    status_code=status.HTTP_201_CREATED,
)
def create_chat(
    payload: ChatCreate,
    db: Session = Depends(get_db),
) -> ChatOut:
    chat = chats_repo.create_chat(db, title=payload.title)
    logger.info("Created chat id=%s title=%r", chat.id, chat.title)
    return chat


@router.post(
    "/{chat_id}/messages/",
    response_model=MessageOut,
    status_code=status.HTTP_201_CREATED,
)
def send_message(
    chat_id: int,
    payload: MessageCreate,
    db: Session = Depends(get_db),
) -> MessageOut:
    chat = chats_repo.get_chat(db, chat_id)
    if chat is None:
        logger.warning("Chat not found chat_id=%s", chat_id)
        raise HTTPException(status_code=404, detail="Chat not found")

    msg = messages_repo.create_message(db, chat_id=chat_id, text=payload.text)
    logger.info("Message added chat_id=%s message_id=%s", chat_id, msg.id)
    return msg


@router.get(
    "/{chat_id}",
    response_model=ChatWithMessageOut,
)
def get_chat(
    chat_id: int,
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> ChatWithMessageOut:
    chat = chats_repo.get_chat(db, chat_id)
    if chat is None:
        logger.warning("Chat not found chat_id=%s", chat_id)
        raise HTTPException(status_code=404, detail="Chat not found")

    messages = messages_repo.get_last_messages(db, chat_id, limit)

    return {
        "chat": chat,
        "messages": messages,
    }


@router.delete(
    "/{chat_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db),
) -> None:
    chat = chats_repo.get_chat(db, chat_id)
    if chat is None:
        logger.warning("Chat not found chat_id=%s", chat_id)
        raise HTTPException(status_code=404, detail="Chat not found")

    chats_repo.delete_chat(db, chat)
    logger.info("Deleted chat id=%s", chat_id)
    return None
