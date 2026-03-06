"""
Projects router — CRUD for monitoring projects.
Creating a project triggers background data collection.
"""

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.project import Project
from app.models.collected_data import CollectedData
from app.schemas.project import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse,
    ProjectListResponse,
    ALLOWED_PLATFORMS,
)
from app.utils.security import get_current_user

router = APIRouter(prefix="/api/projects", tags=["Projects"])


# ── Helper: build response with data_count ──
async def _project_response(project: Project, db: AsyncSession) -> ProjectResponse:
    """Build a ProjectResponse with the count of collected data items."""
    result = await db.execute(
        select(func.count(CollectedData.id)).where(
            CollectedData.project_id == project.id
        )
    )
    count = result.scalar() or 0
    resp = ProjectResponse.model_validate(project)
    resp.data_count = count
    return resp


# ───────────────────────── CREATE PROJECT ─────────────────────────

@router.post(
    "",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new monitoring project",
)
async def create_project(
    payload: ProjectCreate,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a project and start collecting data in the background.

    - **name**: project name
    - **description**: optional description
    - **keywords**: list of 1–20 keywords to monitor
    - **start_date / end_date**: timeframe for data collection
    - **platforms**: list of platforms — allowed: `twitter`, `instagram`, `facebook`
    """
    # Validate platforms
    invalid = [p for p in payload.platforms if p.lower() not in ALLOWED_PLATFORMS]
    if invalid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid platforms: {invalid}. Allowed: {ALLOWED_PLATFORMS}",
        )

    # Validate timeframe
    if payload.end_date <= payload.start_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="end_date must be after start_date",
        )

    # Clean keywords (strip whitespace, lowercase, deduplicate)
    clean_keywords = list({kw.strip().lower() for kw in payload.keywords if kw.strip()})
    if not clean_keywords:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one non-empty keyword is required",
        )

    # Create project
    project = Project(
        user_id=current_user.id,
        name=payload.name,
        description=payload.description,
        keywords=clean_keywords,
        start_date=payload.start_date,
        end_date=payload.end_date,
        platforms=[p.lower() for p in payload.platforms],
        status="created",
    )
    db.add(project)
    await db.flush()
    await db.refresh(project)

    # Trigger background data collection
    from app.services.data_collector import collect_data_for_project

    background_tasks.add_task(collect_data_for_project, project.id)

    return await _project_response(project, db)


# ───────────────────────── LIST PROJECTS ──────────────────────────

@router.get(
    "",
    response_model=ProjectListResponse,
    summary="List all projects for current user",
)
async def list_projects(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Project)
        .where(Project.user_id == current_user.id)
        .order_by(Project.created_at.desc())
    )
    projects = result.scalars().all()

    responses = []
    for p in projects:
        responses.append(await _project_response(p, db))

    return ProjectListResponse(projects=responses, total=len(responses))


# ───────────────────────── GET PROJECT ────────────────────────────

@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
    summary="Get a specific project by ID",
)
async def get_project(
    project_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.user_id == current_user.id,
        )
    )
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    return await _project_response(project, db)


# ───────────────────────── UPDATE PROJECT ─────────────────────────

@router.put(
    "/{project_id}",
    response_model=ProjectResponse,
    summary="Update a project",
)
async def update_project(
    project_id: str,
    payload: ProjectUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.user_id == current_user.id,
        )
    )
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Apply updates (only non-None fields)
    update_data = payload.model_dump(exclude_unset=True)

    if "platforms" in update_data:
        invalid = [p for p in update_data["platforms"] if p.lower() not in ALLOWED_PLATFORMS]
        if invalid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid platforms: {invalid}. Allowed: {ALLOWED_PLATFORMS}",
            )
        update_data["platforms"] = [p.lower() for p in update_data["platforms"]]

    if "keywords" in update_data:
        update_data["keywords"] = list(
            {kw.strip().lower() for kw in update_data["keywords"] if kw.strip()}
        )

    for key, value in update_data.items():
        setattr(project, key, value)

    await db.flush()
    await db.refresh(project)
    return await _project_response(project, db)


# ───────────────────────── DELETE PROJECT ─────────────────────────

@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a project and all its collected data",
)
async def delete_project(
    project_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.user_id == current_user.id,
        )
    )
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    await db.delete(project)
