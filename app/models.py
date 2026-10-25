"""Database models (Phase 3).

Docs:
- https://flask-sqlalchemy.readthedocs.io/en/stable/quickstart/
- https://flask-sqlalchemy.readthedocs.io/en/stable/models/
- https://flask-migrate.readthedocs.io/en/latest/
"""

from app.extensions import db


class Artist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # TODO: Spotify ID, name


class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # TODO: Ticketmaster event ID, artist FK, venue, date, ticket URL, notified


class UserCity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # TODO: city name
