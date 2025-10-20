from fastapi import FastAPI, Depends, HTTPException, status
from app.auth import verify_token
from app.schemas import AccessRequest
from app.events import log_access_event

app = FastAPI(title="Smart Access Control System")

def get_current_user(token: str):
    user = verify_token(token)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return user

@app.post("/access")
async def request_access( AccessRequest, current_user: str = Depends(get_current_user)):
    authorized = True  # Тут має бути реальна логіка авторизації

    if authorized:
        log_access_event(data.user_id, success=True)
        return {"message": "Access granted"}
    else:
        log_access_event(data.user_id, success=False)
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
