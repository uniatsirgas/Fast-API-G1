from fastapi import FastAPI
from app.routes.users import router as users_router

app = FastAPI(
    title="User Entries API",
    description="API simple para crear, listar, obtener, actualizar y borrar usuarios.",
    version="0.1.0",
)

app.include_router(users_router, prefix="/users", tags=["users"])

@app.get("/", tags=["health"])
def root():
    return {"status": "ok"}
