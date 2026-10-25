from flask import Blueprint, jsonify, redirect, session
import secrets
from app import spotify


bp = Blueprint("main", __name__)


@bp.get("/health")
def health():
    return jsonify(status="ok")


@bp.get("/login")
def login():
    state = secrets.token_urlsafe(16)
    session["oauth_state"] = state
    return redirect(spotify.get_auth_url(state))


@bp.get("/callback")
def callback():
    # TODO (Phase 1): read the `code` query param and pass it to spotify.exchange_code()
    raise NotImplementedError


# TODO (Phase 8): GET /api/events with optional ?artist= filter
