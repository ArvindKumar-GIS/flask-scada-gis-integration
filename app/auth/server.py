from authlib.integrations.flask_oauth2 import (
    AuthorizationServer
)

from app.extensions import db

from app.models.oauth_client import OAuthClient
from app.models.oauth_token import OAuthToken

from app.auth.grants import (
    MyAuthorizationCodeGrant,
    MyOpenIdCodeGrant
)

from datetime import (datetime,timezone)


def query_client(client_id):

    return OAuthClient.query.filter_by(
        client_id=client_id
    ).first()


def save_token(token, request):

    client = request.client

    user_id = None

    if request.user:

        user_id = request.user.id


    oauth_token = OAuthToken(

        access_token=token["access_token"],

        refresh_token=token.get(
            "refresh_token"
        ),

        client_id=client.client_id,

        user_id=user_id,

        scope=token.get(
            "scope",
            ""
        ),

        expires_at=datetime.fromtimestamp(token["expires_at"],timezone.utc)

    )


    db.session.add(
        oauth_token
    )

    db.session.commit()


authorization_server = AuthorizationServer(

    query_client=query_client,

    save_token=save_token

)


def init_authorization_server(app):

    authorization_server.init_app(app)

    authorization_server.register_grant(
        MyAuthorizationCodeGrant,
        extensions=[MyOpenIdCodeGrant()]
    )