import secrets

from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    mode: str = "DEV"
    docs_user: str = "docsadmin"
    docs_password: str = "docssecret"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


def get_settings() -> Settings:
    try:
        settings = Settings()
    except ValidationError as exc:
        raise RuntimeError(f"Settings validation failed: {exc}") from exc

    if settings.mode not in {"DEV", "PROD"}:
        raise RuntimeError("MODE must be either DEV or PROD")
    return settings


settings = get_settings()
security = HTTPBasic()

app = FastAPI(
    title="Task 6.3",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)


def verify_docs_access(
    credentials: HTTPBasicCredentials = Depends(security),
) -> None:
    valid_username = secrets.compare_digest(credentials.username, settings.docs_user)
    valid_password = secrets.compare_digest(credentials.password, settings.docs_password)

    if not (valid_username and valid_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
            headers={"WWW-Authenticate": "Basic"},
        )


@app.get("/")
def root() -> dict[str, str]:
    return {"mode": settings.mode, "message": "Application is running"}


if settings.mode == "DEV":

    @app.get("/docs", include_in_schema=False)
    def custom_swagger_ui(_: None = Depends(verify_docs_access)) -> Response:
        return get_swagger_ui_html(
            openapi_url="/openapi.json",
            title=f"{app.title} - Swagger UI",
        )


    @app.get("/openapi.json", include_in_schema=False)
    def openapi_endpoint(_: None = Depends(verify_docs_access)) -> JSONResponse:
        return JSONResponse(app.openapi())


elif settings.mode == "PROD":
    pass
