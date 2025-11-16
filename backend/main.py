from fastapi import FastAPI,APIRouter
from api.upload_route import router as upload_router
from api.login_route import router as login_route
app=FastAPI(title="NOte Genrator backend")

@app.get("/")
async def main():
    return {"Message":"Hello from backend"}
app.include_router(login_route)
app.include_router(upload_router)

