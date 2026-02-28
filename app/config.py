# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuración base para Flask."""
    SECRET_KEY = os.getenv("SECRET_KEY", "clave-por-defecto-insegura")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-clave-insegura")

class DevelopmentConfig(Config):
    """Configuración para desarrollo local."""
    DEBUG = True

class ProductionConfig(Config):
    """Configuración para producción."""
    DEBUG = False
    SQLALCHEMY_ECHO = False
