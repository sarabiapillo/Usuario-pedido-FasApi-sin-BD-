from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Configuración de la aplicación"""
    
    SERVICE_NAME: str = "usuarios-service"
    PORT: int = 8000
    DATA_FILE_PATH: str = "data/usuarios.json"
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "info"
    
    class Config:
        env_file = ".env"

settings = Settings()