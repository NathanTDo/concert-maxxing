from flask import Blueprint, jsonify, redirect, session, request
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
    saved_state = session.pop("oauth_state", None)
    error = request.args.get("error")
    if error:
        return "Error, user cancelled", 400
    state = request.args.get("state")
    if state != saved_state or not saved_state:
        return "Error, invalid state", 400
    code = request.args.get("code")
    if not code:
        return "Error, no code", 400
    tokens = spotify.exchange_code(code)
    return jsonify(spotify.get_top_artists(tokens["access_token"]))

# TODO (Phase 8): GET /api/events with optional ?artist= filter
