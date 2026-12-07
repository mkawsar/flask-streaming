from flask import Flask

from app.common.exceptions import register_error_handlers
from app.config.settings import Config
from app.extensions import cors
from app.extensions.database import mongo
from app.extensions.jwt import jwt
from app.extensions.swagger import register_swagger
from app.api.v1 import api_v1


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    cors.init_app(app)
    mongo.init_app(app)
    jwt.init_app(app)
    register_error_handlers(app)
    register_swagger(app)

    app.register_blueprint(api_v1)
    return app
