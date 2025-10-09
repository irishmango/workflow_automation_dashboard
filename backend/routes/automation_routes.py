from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from core.database import SessionLocal
from models.automation import Automation
from schemas.automation_schema import AutomationCreate, AutomationOut
from services.runner import run_automation
from services.scheduler import schedule_or_remove_job  # keep only this one
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/automations", tags=["Automations"])

# --- New: update schema ---
class AutomationUpdate(BaseModel):
    name: Optional[str] = None
    trigger: Optional[str] = None
    action: Optional[str] = None
    config: Optional[dict] = None
    schedule_cron: Optional[str] = None
    enabled: Optional[bool] = None

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.get("/", response_model=list[AutomationOut])
async def list_automations(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Automation))
    return result.scalars().all()

@router.post("/", response_model=AutomationOut)
async def create_automation(data: AutomationCreate, db: AsyncSession = Depends(get_db)):
    automation = Automation(**data.dict())
    db.add(automation)
    await db.commit()
    await db.refresh(automation)
    schedule_or_remove_job(automation)   # schedule immediately
    return automation

@router.post("/{automation_id}/run")
async def run_automation_endpoint(automation_id: int, db: AsyncSession = Depends(get_db)):
    automation = await db.get(Automation, automation_id)
    if not automation:
        raise HTTPException(status_code=404, detail="Automation not found")
    return await run_automation(automation, db)

# --- New: PATCH to update and hot-reload schedule ---
@router.patch("/{automation_id}", response_model=AutomationOut)
async def update_automation(automation_id: int, data: AutomationUpdate, db: AsyncSession = Depends(get_db)):
    automation = await db.get(Automation, automation_id)
    if not automation:
        raise HTTPException(status_code=404, detail="Automation not found")

    update_data = data.dict(exclude_unset=True)
    for k, v in update_data.items():
        setattr(automation, k, v)

    await db.commit()
    await db.refresh(automation)

    # hot-reload scheduler (add/update/remove job)
    schedule_or_remove_job(automation)
    return automation