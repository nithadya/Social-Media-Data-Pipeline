from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.chat import ChatSession, ChatMessage
from app.models.project import Project
from app.models.user import User
from app.schemas.chat import (
    ChatSendMessage,
    ChatResponse,
    ChatMessageResponse,
    ChatHistoryResponse,
    ChatSessionListResponse,
)
from app.services.llm_service import generate_reply
from app.utils.security import get_current_user

router = APIRouter(prefix="/api/projects/{project_id}/chat", tags=["Chat"])


@router.post("/", response_model=ChatResponse)
async def send_message(
    project_id: str,
    data: ChatSendMessage,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # Verify project access
    project = await db.get(Project, project_id)
    if not project or project.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Project not found")

    # Get or create session
    if data.session_id:
        session = await db.get(ChatSession, data.session_id)
        if not session or session.user_id != current_user.id:
            raise HTTPException(status_code=404, detail="Chat session not found")
    else:
        session = ChatSession(project_id=project_id, user_id=current_user.id)
        db.add(session)
        await db.commit()
        await db.refresh(session)

    # Save user message
    user_msg = ChatMessage(session_id=session.id, role="user", content=data.message)
    db.add(user_msg)
    await db.commit()

    # Load conversation history for context
    history_result = await db.execute(
        select(ChatMessage)
        .where(ChatMessage.session_id == session.id)
        .order_by(ChatMessage.created_at)
    )
    history = [{"role": m.role, "content": m.content} for m in history_result.scalars().all()]

    # Generate LLM reply
    reply_text = await generate_reply(db, project_id, history)

    # Save assistant message
    assistant_msg = ChatMessage(session_id=session.id, role="assistant", content=reply_text)
    db.add(assistant_msg)
    await db.commit()
    await db.refresh(assistant_msg)

    return ChatResponse(
        session_id=session.id,
        reply=ChatMessageResponse.model_validate(assistant_msg),
    )


@router.get("/sessions", response_model=ChatSessionListResponse)
async def list_sessions(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(ChatSession)
        .where(ChatSession.project_id == project_id, ChatSession.user_id == current_user.id)
        .order_by(ChatSession.created_at.desc())
    )
    sessions = result.scalars().all()
    return ChatSessionListResponse(
        sessions=[{"id": s.id, "created_at": s.created_at.isoformat()} for s in sessions]
    )


@router.get("/sessions/{session_id}", response_model=ChatHistoryResponse)
async def get_history(
    project_id: str,
    session_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    session = await db.get(ChatSession, session_id)
    if not session or session.user_id != current_user.id or session.project_id != project_id:
        raise HTTPException(status_code=404, detail="Chat session not found")

    result = await db.execute(
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at)
    )
    messages = [ChatMessageResponse.model_validate(m) for m in result.scalars().all()]
    return ChatHistoryResponse(session_id=session_id, messages=messages)


@router.delete("/sessions/{session_id}", status_code=204)
async def delete_session(
    project_id: str,
    session_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    session = await db.get(ChatSession, session_id)
    if not session or session.user_id != current_user.id or session.project_id != project_id:
        raise HTTPException(status_code=404, detail="Chat session not found")
    await db.delete(session)
    await db.commit()
