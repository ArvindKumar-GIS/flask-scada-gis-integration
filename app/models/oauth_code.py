from datetime import datetime,timezone

from app.extensions import db

class OAuthCode(db.Model):
    __tablename__= "oauth_codes"

    id = db.Column(
        db.Integer,
        primary_key = True
    )

    code = db.Column(
        db.String(255),
        unique = True,
        nullable = False
    )

    client_id = db.Column(
        db.String(100),
        nullable=False
    )

    redirect_uri = db.Column(
        db.Text,
        nullable = False
    )

    user_id = db.Column(
        db.Integer,
        nullable = False
    )
    scope = db.Column(
        db.Text,
        nullable = False
    )

    code_challenge = db.Column(
        db.String(255),
        nullable = True
    )

    code_challenge_method = db.Column(
        db.String(50),
        nullable = True
    )

    nonce = db.Column(
        db.String(255),
        nullable=True
    )

    expires_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False
    )

    used = db.Column(
        db.Boolean,
        nullable = False,
        default = False
    )

    def get_redirect_uri(self):
        return self.redirect_uri

    def get_scope(self):
        return self.scope

    def get_expires_at(self):
        return self.expires_at
    
    def get_user_id(self):
        return self.user_id
    
    def is_expired(self):
        return(
            datetime.now(timezone.utc)>=self.expires_at
        )
    def get_amr(self):
        return None

    def get_acr(self):
        return None

    def get_auth_time(self):
        return self.auth_time

    def get_nonce(self):
        return self.nonce



