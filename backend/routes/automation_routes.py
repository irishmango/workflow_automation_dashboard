from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from core.database import SessionLocal
from models.automation import Automation
from schemas.automation_schema import AutomationCreate, AutomationOut
from services.runner import run_automation

router = APIRouter(prefix="/automations", tags=["Automations"])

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
    return automation

@router.post("/{automation_id}/run")
async def run_automation_endpoint(automation_id: int, db: AsyncSession = Depends(get_db)):
    automation = await db.get(Automation, automation_id)
    if not automation:
        raise HTTPException(status_code=404, detail="Automation not found")
    return await run_automation(automation, db)