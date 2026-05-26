from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import inspect

from .database import engine, Base
from .routers import auth, questionnaire, response

inspector = inspect(engine)
if inspector.has_table("questionnaires"):
    columns = [col["name"] for col in inspector.get_columns("questionnaires")]
    if "share_code" not in columns:
        Base.metadata.drop_all(bind=engine)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Questionnaire System", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(questionnaire.router)
app.include_router(response.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok"}
