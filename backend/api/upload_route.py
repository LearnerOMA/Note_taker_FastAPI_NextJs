from fastapi import APIRouter,UploadFile , Depends
from utils.uuid_utils import Utility
from services.file_services import FolderServices,FileServices
router = APIRouter(prefix="/uploads",tags=["Uploads"])

@router.post("/")
async def upload_multiple_files(user_name:str,files:list[UploadFile],session_sevice:Utility=Depends(Utility),folder_service:FolderServices=Depends(FolderServices),file_services:FileServices=Depends(FileServices)):
    session_id = session_sevice.genrate_sessionid()
    session_folder = folder_service.create_folder(user_name,session_id)
    results=[]

    for uploded_file in files:
        writer_result=await file_services.write_uploded_files(user_name,session_id,path=session_folder,file=uploded_file)
        results.append(writer_result)

    return {
        "Status" : "Success",
        "Folder" : f"Created new folder at {session_folder}",
        "File names" : [f"file name : {file.filename} , content type {file.content_type}" for file in files]
     }
