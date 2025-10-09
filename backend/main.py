from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers
from routes.automation_routes import router as automation_router
from routes.log_routes import router as log_router

# Scheduler (no circular imports)
from services.scheduler import scheduler, load_scheduled_jobs

app = FastAPI(title="Workflow Automation Dashboard")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health
@app.get("/")
async def root():
    return {"message": "Backend running"}

# Routers
app.include_router(automation_router)
app.include_router(log_router)

# Scheduler lifecycle
@app.on_event("startup")
async def startup_event():
    scheduler.start()
    await load_scheduled_jobs()
    print("✅ Scheduler started and automations loaded.")

@app.on_event("shutdown")
async def shutdown_event():
    scheduler.shutdown(wait=False)
    print("🛑 Scheduler stopped.")