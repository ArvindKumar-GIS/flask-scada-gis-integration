from authlib.integrations.flask_oauth2 import (
    ResourceProtector
   
)

from authlib.oauth2.rfc6750 import (
    BearerTokenValidator
)

from app.models.oauth_token import (
    OAuthToken
)


class MyBearerTokenValidator(
    BearerTokenValidator
):

    def authenticate_token(
        self,
        token_string
    ):

        return OAuthToken.query.filter_by(
            access_token=token_string,
            revoked=False
        ).first()


    def token_revoked(
        self,
        token
    ):

        return token.revoked


    def token_expired(
        self,
        token
    ):

        return token.is_expired()


require_oauth = ResourceProtector()

require_oauth.register_token_validator(
    MyBearerTokenValidator()
)