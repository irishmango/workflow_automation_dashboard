import os
import json
import aiohttp
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from models.automation import Automation
from models.log import AutomationLog

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

async def run_automation(automation: Automation, db: AsyncSession):
    status = "success"
    message = ""

    try:
        # Slack action
        if automation.action == "slack_message":
            if not SLACK_WEBHOOK_URL:
                raise ValueError("Slack webhook URL not configured")

            text = automation.config.get("text", f"Automation '{automation.name}' triggered!")
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    SLACK_WEBHOOK_URL,
                    headers={"Content-Type": "application/json"},
                    data=json.dumps({"text": text}),
                ) as resp:
                    if resp.status != 200:
                        raise RuntimeError(f"Slack API error: {resp.status}")
            message = f"Sent Slack message: {text}"

        else:
            message = f"No action handler for '{automation.action}'"

    except Exception as e:
        status = "error"
        message = str(e)

    log = AutomationLog(automation_id=automation.id, status=status, message=message)
    db.add(log)
    await db.commit()
    return {"status": status, "message": message}