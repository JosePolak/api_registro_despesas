from dotenv import load_dotenv
load_dotenv()

from flask import Flask

from app.config import DevelopmentConfig
from app.extensions import db, migrate
from app.routes.despesa_routes import despesa_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(DevelopmentConfig)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(despesa_bp)

    return app
