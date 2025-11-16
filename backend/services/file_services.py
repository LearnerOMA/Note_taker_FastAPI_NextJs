import os
import shutil
from fastapi import UploadFile
from fastapi.concurrency import run_in_threadpool
from services import path_service
import aiofiles
from PyPDF2 import PdfReader
import docx

class FolderServices:
    def __init__(self):
        pass

    def create_folder(self,user_name:str,session_id:str|None=None) -> str:
        user_dir=os.path.join(path_service.upload_path,user_name)
        if not os.path.exists(user_dir):
            print("Creating the user folder ,",user_name)
            os.makedirs(user_dir,exist_ok=True)

        if session_id :
            user_session_dir=os.path.join(user_dir,session_id)
            os.makedirs(user_session_dir,exist_ok=True)
            return user_session_dir

        return user_dir


class FileServices:

    def __init__(self):
        self.Folder_service = FolderServices()
        self.reader = PdfReader()

    async def write_uploded_files(self,user_name:str,session_id:str,path:str,file:UploadFile):
        if not os.path.exists(path):
            self.Folder_service.create_folder(user_name,session_id)

        file_path = os.path.join(path,file.filename)
        try:
            async with aiofiles.open(file_path,"wb")  as out_file: # best for multiusers
                 while chunk:= await file.read(1024*1024*2):
                    out_file.write(chunk)
#---------------------------------------old way-----------------------------------------#                    
            # content = await file.read()

            # with open(file_path,"wb") as f:
            #     f.write(content)
            
            # status = "Written completed"
            return {
                "file_path": file_path,
                "filename": file.filename,
                "status": "write_complete"
            }
        
        except Exception as e:
            return {
                "file_path": file_path,
                "filename": file.filename,
                "status": "write_failed",
                "error": str(e)
            }

    def read_pdf_sync(self,path) -> str: 
        reader = PdfReader(path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        return text

    async def read_pdf(self,path):
        try:
            return await run_in_threadpool(self.read_pdf_sync,path)
        except Exception as e:
            return f"Failed to read PDF: {str(e)}"
        
    def read_docx_sync(self, path):
        doc = docx.Document(path)
        return "\n".join([p.text for p in doc.paragraphs])

    async def read_docx(self, path):
        return await run_in_threadpool(self.read_docx_sync, path)

        