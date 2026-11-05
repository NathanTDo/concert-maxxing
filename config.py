import os

from dotenv import load_dotenv

load_dotenv()


def _database_url():
    url = os.environ.get("DATABASE_URL", "postgresql://localhost/concert_maxxing")
    # Railway/Heroku-style URLs use the "postgres://" scheme, which SQLAlchemy 2.x rejects.
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev")
    SQLALCHEMY_DATABASE_URI = _database_url()

    SPOTIFY_CLIENT_ID = os.environ.get("SPOTIFY_CLIENT_ID")
    SPOTIFY_CLIENT_SECRET = os.environ.get("SPOTIFY_CLIENT_SECRET")
    SPOTIFY_REDIRECT_URI = os.environ.get("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:5001/callback")

    TICKETMASTER_API_KEY = os.environ.get("TICKETMASTER_API_KEY")

    DISCORD_BOT_TOKEN = os.environ.get("DISCORD_BOT_TOKEN")
    DISCORD_USER_ID = os.environ.get("DISCORD_USER_ID")

    MY_CITY = os.environ.get("MY_CITY", "San Francisco")
    MY_STATE = os.environ.get("MY_STATE", "CALIFORNIA")
    MY_STATE_CODE = os.environ.get("MY_STATE_CODE", "CA")



class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
