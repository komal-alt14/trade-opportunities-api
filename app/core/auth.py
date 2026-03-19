from fastapi import Header, HTTPException

API_KEY = "mysecretkey"

def verify_token(x_api_key: str = Header(..., alias="x-api-key")):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")