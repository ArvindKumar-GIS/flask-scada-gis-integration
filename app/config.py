import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-secret-key"
    )

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    OAUTH2_TOKEN_EXPIRES_IN ={
        "authorization_code":3600
    }
        
    OAUTH2_REFRESH_TOKEN_GENERATOR = True

   