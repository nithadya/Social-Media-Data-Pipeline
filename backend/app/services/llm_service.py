import asyncio
import logging
from typing import Optional

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.models.collected_data import CollectedData
from app.models.project import Project

logger = logging.getLogger(__name__)


async def _build_context(db: AsyncSession, project_id: str) -> str:
    """Build LLM context from project data."""
    project = await db.get(Project, project_id)
    if not project:
        return "No project found."

    # Get stats
    count_result = await db.execute(
        select(func.count()).where(CollectedData.project_id == project_id)
    )
    total = count_result.scalar() or 0

    # Platform counts
    platform_result = await db.execute(
        select(CollectedData.platform, func.count())
        .where(CollectedData.project_id == project_id)
        .group_by(CollectedData.platform)
    )
    platform_counts = {row[0]: row[1] for row in platform_result.all()}

    # Recent posts (limit 50 to stay within token limits)
    posts_result = await db.execute(
        select(CollectedData)
        .where(CollectedData.project_id == project_id)
        .order_by(CollectedData.collected_at.desc())
        .limit(50)
    )
    posts = posts_result.scalars().all()

    # Build context string
    lines = [
        f"PROJECT: {project.name}",
        f"DESCRIPTION: {project.description or 'N/A'}",
        f"KEYWORDS: {', '.join(project.keywords)}",
        f"PLATFORMS: {', '.join(project.platforms)}",
        f"TIMEFRAME: {project.timeframe_type}",
        f"TOTAL POSTS COLLECTED: {total}",
        "",
        "PLATFORM BREAKDOWN:",
    ]
    for platform, count in platform_counts.items():
        lines.append(f"  - {platform}: {count} posts")

    lines.append("")
    lines.append("SAMPLE DATA (most recent):")
    for i, post in enumerate(posts, 1):
        engagement = f"{post.likes} likes, {post.comments} comments"
        content_preview = (post.content or "")[:200]
        lines.append(
            f"{i}. [{post.platform}] @{post.author_username} | {content_preview} | {engagement}"
        )

    return "\n".join(lines)


def _call_gemini(system_context: str, messages: list[dict]) -> str:
    """Call Gemini API synchronously."""
    import google.generativeai as genai

    genai.configure(api_key=settings.GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-2.0-flash")

    prompt_parts = [f"SYSTEM CONTEXT:\n{system_context}\n\n"]
    for msg in messages:
        role_label = "USER" if msg["role"] == "user" else "ASSISTANT"
        prompt_parts.append(f"{role_label}: {msg['content']}\n")
    prompt_parts.append("ASSISTANT:")

    response = model.generate_content("".join(prompt_parts))
    return response.text


def _call_groq(system_context: str, messages: list[dict]) -> str:
    """Call Groq API synchronously."""
    from groq import Groq

    client = Groq(api_key=settings.GROQ_API_KEY)
    api_messages = [
        {"role": "system", "content": f"You are a social media data analyst assistant.\n\n{system_context}"}
    ]
    for msg in messages:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=api_messages,
        temperature=0.3,
        max_tokens=1024,
    )
    return response.choices[0].message.content


async def generate_reply(
    db: AsyncSession,
    project_id: str,
    messages: list[dict],
) -> str:
    """Generate LLM reply using available provider (Gemini or Groq)."""
    context = await _build_context(db, project_id)

    # Try Gemini first, fall back to Groq
    if settings.GEMINI_API_KEY:
        try:
            return await asyncio.to_thread(_call_gemini, context, messages)
        except Exception as e:
            logger.warning(f"Gemini failed, trying Groq: {e}")

    if settings.GROQ_API_KEY:
        try:
            return await asyncio.to_thread(_call_groq, context, messages)
        except Exception as e:
            logger.error(f"Groq failed: {e}")
            raise

    raise ValueError("No LLM API key configured. Set GEMINI_API_KEY or GROQ_API_KEY in .env")
