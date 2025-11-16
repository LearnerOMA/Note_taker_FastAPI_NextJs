from uuid import uuid4
class Utility:
    def genrate_sessionid(seft) -> str:
        return str(uuid4())
