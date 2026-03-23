from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings): 
    app_name: str = "My FastAPI Lab with DB" 
    database_url: str = "sqlite+aiosqlite:///./app.db" 
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings() 