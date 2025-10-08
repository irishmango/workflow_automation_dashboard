from sqlalchemy.ext.asyncio import AsyncSession
from models.automation import Automation
from models.log import AutomationLog
from datetime import datetime

async def run_automation(automation: Automation, db: AsyncSession):
    try:
        # Here you’d branch by automation.action and call integrations
        # e.g., if automation.action == "slack_message": await send_slack(...)
        status = "success"
        message = f"Automation '{automation.name}' executed at {datetime.utcnow().isoformat()}Z"
    except Exception as e:
        status = "error"
        message = str(e)

    log = AutomationLog(automation_id=automation.id, status=status, message=message)
    db.add(log)
    await db.commit()
    return {"status": status, "message": message}