from dotenv import load_dotenv
import os

def load_settings():
    """Carga las variables de entorno desde el archivo .env"""
    load_dotenv()
    
    settings = {
        "APP_NAME": os.getenv("APP_NAME", "Sistema Usuarios"),
        "APP_VERSION": os.getenv("APP_VERSION", "1.0"),
        "ADMIN_USER": os.getenv("ADMIN_USER", "admin")
    }
    
    return settings
