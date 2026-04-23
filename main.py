from fastapi import FastAPI
from pydantic import BaseModel
import secrets

app = FastAPI()

# mã mẫu
VALID_CODES = ["123456", "ALIEVO"]

SESSIONS = {}

class VerifyInput(BaseModel):
    access_code: str

@app.post("/verify-access")
def verify_access(data: VerifyInput):
    if data.access_code not in VALID_CODES:
        return {"validated": False}

    token = "st_" + secrets.token_hex(8)

    SESSIONS[token] = True

    return {
        "validated": True,
        "session_token": token
    }