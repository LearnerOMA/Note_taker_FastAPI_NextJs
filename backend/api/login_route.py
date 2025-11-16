from fastapi import APIRouter,Depends
from services.file_services import FolderServices
router = APIRouter(prefix="/login",tags=["Login"])

@router.get("/{user_name}")
async def user(user_name:str,fs:FolderServices=Depends(FolderServices)):
    user_name = user_name.lower()
    user_folder = fs.create_folder(user_name)
    return {
        "message": f"User folder ready at {user_folder}",
        "user": user_name,
        "status": "success"
    }