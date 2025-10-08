from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.automation_routes import router as automation_router
from routes.log_routes import router as log_router

app = FastAPI(title="Workflow Automation Dashboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Backend running"}

app.include_router(automation_router)
app.include_router(log_router)