from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = 'development'
    log_level: str = 'INFO'
    database_url: str = 'sqlite+aiosqlite:///./data/pulse_soroush.db'
    soroush_bot_token: str = ''
    support_username: str = ''
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()
