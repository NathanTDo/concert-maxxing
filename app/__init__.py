from flask import Flask

from config import Config
from app.extensions import db, migrate


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app import models  # noqa: F401  (registers models with Flask-Migrate)
    from app.routes import bp

    app.register_blueprint(bp)

    # TODO (Phase 6): start the scheduler from app/scheduler.py here.

    return app
