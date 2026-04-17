import secrets

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

app = FastAPI(title="Task 6.1")
security = HTTPBasic()

VALID_USERNAME = "admin"
VALID_PASSWORD = "secret123"


def authenticate(credentials: HTTPBasicCredentials = Depends(security)) -> None:
    valid_username = secrets.compare_digest(credentials.username, VALID_USERNAME)
    valid_password = secrets.compare_digest(credentials.password, VALID_PASSWORD)

    if not (valid_username and valid_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )


@app.get("/login")
def login(_: None = Depends(authenticate)) -> dict[str, str]:
    return {"message": "You got my secret, welcome"}

