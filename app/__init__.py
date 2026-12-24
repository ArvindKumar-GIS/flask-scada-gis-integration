from app.extensions import db
from app.models.user import User
from app.models.oauth_client import OAuthClient
from app.models.oauth_code import OAuthCode
from app.models.oauth_token import OAuthToken
from flask import Flask
from app.config import Config
from app.extensions import migrate
from app.auth.oidc_route import oidc_bp
from app.models.device import Device
from app.models.telemetry import Telemetry
from app.auth.server import (
        init_authorization_server
    )
from app.auth.routes import auth_bp
from app.api.scada import scada_bp




def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    migrate.init_app(app,db)

    

    init_authorization_server(app)

    

    app.register_blueprint(
        auth_bp,
        url_prefix="/oauth"
    )

    app.register_blueprint(
        oidc_bp
    )

    app.register_blueprint(
        scada_bp
    )

    return app




