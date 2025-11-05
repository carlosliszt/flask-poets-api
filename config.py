import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_NAME = os.getenv('DB_NAME', 'poesia')
    DB_PORT = int(os.getenv('DB_PORT', 3306))

    JWT_SECRET = os.getenv('JWT_SECRET', 'chave_super_secreta')
    JWT_EXPIRES_IN = int(os.getenv('JWT_EXPIRES_IN', 86400))

    PORT = int(os.getenv('PORT', 3000))
    DEBUG = os.getenv('DEBUG', 'True') == 'True'

