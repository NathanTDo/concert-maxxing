"""Spotify Web API client (Phase 1).

Docs:
- https://developer.spotify.com/documentation/web-api/tutorials/code-flow
- https://developer.spotify.com/documentation/web-api/reference/get-users-top-artists-and-tracks
"""

from urllib.parse import urlencode
from flask import current_app
import requests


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
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri" : current_app.config["SPOTIFY_REDIRECT_URI"]
    }
    response = requests.post(
        "https://accounts.spotify.com/api/token",
        data=data,
        auth=(current_app.config["SPOTIFY_CLIENT_ID"], current_app.config["SPOTIFY_CLIENT_SECRET"])
    )

    response.raise_for_status()
    return response.json()


def refresh_access_token():
    raise NotImplementedError


def get_top_artists(access_token):
    """Return a list of {"id": ..., "name": ...} dicts."""
    response = requests.get(
        "https://api.spotify.com/v1/me/top/artists",
        headers = {"Authorization": f"Bearer {access_token}"},
        params = {
            "time_range": "medium_term",
            "limit": 20,
            "offset": 0
        }
    )
    response.raise_for_status()
    data = response.json()
    return [{"id": artist["id"], "name": artist["name"]} for artist in data["items"]]