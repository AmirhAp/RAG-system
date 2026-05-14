from fastapi import FastAPI

from app.modules.ingest.router import router as ingest_router


app = FastAPI()
app.include_router(ingest_router)

