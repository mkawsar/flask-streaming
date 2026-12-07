from flask import Blueprint

from app.modules.auth import auth_routes
from app.modules.users import users_routes

api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")
api_v1.register_blueprint(auth_routes, url_prefix="/auth")
api_v1.register_blueprint(users_routes, url_prefix="/users")
