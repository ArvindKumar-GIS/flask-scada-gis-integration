from datetime import datetime,timezone
from app.extensions import db

class OAuthToken(db.Model):
    __tablename__ = "oauth_tokens"

    id = db.Column(
        db.Integer,
        primary_key = True
    )

    access_token = db.Column(
        db.String(255),
        unique = True,
        nullable = False
    )

    refresh_token = db.Column(
        db.String(255),
        unique = True,
        nullable = True
    )

    client_id = db.Column(
        db.String(100),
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

    expires_at = db.Column(
        db.DateTime(timezone=True),
        nullable =False
    )

    revoked = db.Column(
        db.Boolean,
        nullable = False,
        default = False
    )

    def check_client(self,client):
        return self.client_id==client.client_id

    def expires_at(self):
        return self.expires_at
    
    def get_scope(self):
        return self.scope
    def is_expired(self):
        return(
            datetime.now(timezone.utc)>=self.expires_at
        )
    def is_revoked(self):
        return self.revoked
    
