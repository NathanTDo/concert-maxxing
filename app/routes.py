from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)


@bp.get("/health")
def health():
    return jsonify(status="ok")


@bp.get("/login")
def login():
    # TODO (Phase 1): redirect to spotify.get_auth_url()
    raise NotImplementedError


@bp.get("/callback")
def callback():
    # TODO (Phase 1): read the `code` query param and pass it to spotify.exchange_code()
    raise NotImplementedError


# TODO (Phase 8): GET /api/events with optional ?artist= filter
