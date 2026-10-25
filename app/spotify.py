"""Spotify Web API client (Phase 1).

Docs:
- https://developer.spotify.com/documentation/web-api/tutorials/code-flow
- https://developer.spotify.com/documentation/web-api/reference/get-users-top-artists-and-tracks
"""


def get_auth_url():
    raise NotImplementedError


def exchange_code(code):
    raise NotImplementedError


def refresh_access_token():
    raise NotImplementedError


def get_top_artists():
    """Return a list of {"id": ..., "name": ...} dicts."""
    raise NotImplementedError
