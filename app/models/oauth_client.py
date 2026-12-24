from app.extensions import db


class OAuthClient(db.Model):

    __tablename__ = "oauth_clients"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    client_id = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    client_name = db.Column(
    db.String(200),
    nullable=False
    )
    
    client_secret = db.Column(
        db.String(255),
        nullable=True
    )

    redirect_uri = db.Column(
        db.Text,
        nullable=False
    )


    response_type = db.Column(
        db.String(100),
        nullable=False,
        default="code"
    )


    grant_type = db.Column(
        db.String(100),
        nullable=False,
        default="authorization_code"
    )


    scope = db.Column(
        db.Text,
        nullable=False,
        default=("openid profile email"
                 "device:read",
                 "devce:write",
                 "telemetry:read"
                 "telemetry:write"
                 "alram:read",
                 "alarm:write",
                 "gis:read",
                 "gis:update"
                 )
    )


    token_endpoint_auth_method = db.Column(
        db.String(50),
        nullable=False,
        default="none"
    )


    def get_client_id(self):

        return self.client_id


    def get_default_redirect_uri(self):

        return self.redirect_uri


    def get_allowed_scope(self, scope):

        if not scope:

            return self.scope


        requested = set(
            scope.split()
        )

        allowed = set(
            self.scope.split()
        )


        return " ".join(
            sorted(
                requested.intersection(
                    allowed
                )
            )
        )


    def check_redirect_uri(
        self,
        redirect_uri
    ):

        return (
            redirect_uri
            == self.redirect_uri
        )


    def check_response_type(
        self,
        response_type
    ):

        return (
            response_type
            in self.response_type.split()
        )


    def check_grant_type(
        self,
        grant_type
    ):

        return (
            grant_type
            in self.grant_type.split()
        )


    def check_client_secret(
        self,
        client_secret
    ):

        if self.client_secret is None:

            return True

        return (
            self.client_secret
            == client_secret
        )


    def check_endpoint_auth_method(
        self,
        method,
        endpoint
    ):

        return (
            method
            == self.token_endpoint_auth_method
        )