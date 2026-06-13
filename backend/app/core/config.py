from functools import lru_cache
from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "local"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    frontend_url: AnyHttpUrl = "http://localhost:5173"
    firebase_project_id: str = "printready-india"
    firebase_service_account_json: str | None = None
    firebase_storage_bucket: str = "printready-india.appspot.com"
    razorpay_key_id: str | None = None
    razorpay_key_secret: str | None = None
    razorpay_webhook_secret: str | None = None
    resend_api_key: str | None = None
    email_from: str = "PrintReady India <orders@printready.in>"
    sentry_dsn: str | None = None
    enable_fake_integrations: bool = Field(default=True)


@lru_cache
def get_settings() -> Settings:
    return Settings()

