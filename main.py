from fastapi import FastAPI
from contextlib import asynccontextmanager
from utils.db_config import setup_db_env
import asyncio
from controllers.forms_controller import router as form_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await asyncio.to_thread(setup_db_env)
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def home():
    return {"message": "API is running!"}

app.include_router(form_router)
