from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "WeatherWise"
    database_url: str = "sqlite:///./weatherwise.db"
    secret_key: str = "dev-secret-change-me"
    access_token_expire_minutes: int = 60
    open_meteo_forecast_url: str = "https://api.open-meteo.com/v1/forecast"
    open_meteo_geocoding_url: str = "https://geocoding-api.open-meteo.com/v1/search"
    open_meteo_archive_url: str = "https://archive-api.open-meteo.com/v1/archive"


settings = Settings()
