from datetime import datetime, timedelta, timezone

from authlib.oauth2.rfc6749 import grants
from authlib.oauth2.rfc7636 import CodeChallenge
from authlib.oidc.core import grants as oide_grants

from app.extensions import db
from app.models.oauth_code import OAuthCode
from app.models.user import User
from app.oidc.claims import generate_user_info
from app.oidc.keys import load_jwks


class MyAuthorizationCodeGrant(
    grants.AuthorizationCodeGrant
):
    TOKEN_ENDPOINT_AUTH_METHODS=["none"]

    def save_authorization_code(
        self,
        code,
        request
    ):

        client = request.client
        user = request.user

        auth_code = OAuthCode(
            code=code,

            client_id=client.client_id,

            redirect_uri=request.payload.redirect_uri,

            scope=request.scope,

            user_id=user.id,

            code_challenge=request.payload.data.get(
                "code_challenge"
            ),

            code_challenge_method=request.payload.data.get(
                "code_challenge_method"
            ),

            nonce=request.payload.data.get(
                "nonce"
            ),

            expires_at=(
                datetime.now(timezone.utc)
                + timedelta(minutes=5)
            )
        )

        db.session.add(auth_code)

        db.session.commit()


    def query_authorization_code(
        self,
        code,
        client
    ):

        return OAuthCode.query.filter_by(
            code=code,
            client_id=client.client_id,
            used=False
        ).first()


    def delete_authorization_code(
        self,
        authorization_code
    ):

        authorization_code.used = True

        db.session.commit()


    def authenticate_user(
        self,
        authorization_code
    ):

        return User.query.get(
            authorization_code.user_id
        )

class MyOpenIdCodeGrant(
    oide_grants.OpenIDCode
):

    def resolve_client_private_key(
        self,
        client
    ):

        return load_jwks()


    def exists_nonce(
        self,
        nonce,
        request
    ):

        exists = OAuthCode.query.filter_by(
            client_id=request.payload.client_id,
            nonce=nonce
        ).first()

        return bool(exists)


    def generate_user_info(
        self,
        user,
        scope
    ):

        return generate_user_info(
            user,
            scope
        )


MyAuthorizationCodeGrant.EXTENSIONS = [
    CodeChallenge(
        required=True
    )
]


