"""Spotify Web API client (Phase 1).

Docs:
- https://developer.spotify.com/documentation/web-api/tutorials/code-flow
- https://developer.spotify.com/documentation/web-api/reference/get-users-top-artists-and-tracks
"""

from urllib.parse import urlencode
from flask import current_app


AUTH_URL = "https://accounts.spotify.com/authorize"
SCOPE = 'user-top-read'

def get_auth_url(state):
    params = {
        "response_type": 'code',
        "client_id": current_app.config["SPOTIFY_CLIENT_ID"],
        "scope": SCOPE,
        "redirect_uri": current_app.config["SPOTIFY_REDIRECT_URI"],
        "state": state
    }
    return f"{AUTH_URL}?{urlencode(params)}"


def exchange_code(code):
    raise NotImplementedError


def refresh_access_token():
    raise NotImplementedError


def get_top_artists():
    """Return a list of {"id": ..., "name": ...} dicts."""
    raise NotImplementedError
