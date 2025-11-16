import os
import constant as con

class PathServices:
    _instance=None
    _initialized=False
    def __new__(cls,*args):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    def __init__(self):
        if not self._initialized:
            self.genrated_path = con.GENERATED_PATH
            self.upload_path = con.UPLOAD_PATH
            PathServices._initialized=True


