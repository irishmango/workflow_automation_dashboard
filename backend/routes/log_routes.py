from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from core.database import SessionLocal

router = APIRouter(prefix="/logs", tags=["Logs"])

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.get("/")
async def list_logs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text("SELECT * FROM automation_logs ORDER BY created_at DESC"))
    return result.mappings().all()