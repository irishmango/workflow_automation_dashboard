# /app/services/scheduler.py
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from sqlalchemy import select
from core.database import SessionLocal
from models.automation import Automation
from services.runner import run_automation

scheduler = AsyncIOScheduler()

async def _run_automation_by_id(automation_id: int):
    """Fetch automation by id and run it (used by scheduler jobs)."""
    async with SessionLocal() as db:
        automation = await db.get(Automation, automation_id)
        if automation:
            await run_automation(automation, db)

def schedule_or_remove_job(automation: Automation):
    """Add/refresh a job for this automation, or remove it if disabled/unscheduled."""
    job_id = str(automation.id)
    try:
        scheduler.remove_job(job_id)
    except Exception:
        pass

    if automation.enabled and automation.schedule_cron:
        scheduler.add_job(
            _run_automation_by_id,
            CronTrigger.from_crontab(automation.schedule_cron),
            args=[automation.id],
            id=job_id,
            replace_existing=True,
            misfire_grace_time=30,
        )

async def load_scheduled_jobs():
    """Load enabled automations with cron into the scheduler."""
    async with SessionLocal() as db:
        result = await db.execute(
            select(Automation).where(
                Automation.enabled == True,            # noqa: E712
                Automation.schedule_cron.isnot(None)
            )
        )
        automations = result.scalars().all()

    for auto in automations:
        schedule_or_remove_job(auto)