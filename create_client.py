from app import create_app
from app.extensions import db
from app.models.oauth_client import OAuthClient

app = create_app()

with app.app_context():
    client = OAuthClient(
        client_id="scada-react",
        client_name="SCADA React Application",
        client_secret = None,
        redirect_uri="http://127.0.0.1:5173/callback",
        response_type="code",
        grant_type="authorization_code",
        scope="openid profile email",
        token_endpoint_auth_method="none"
    )

    db.session.add(client)
    db.session.commit()

    print(
        "OAuth Client Created:", client.client_id
    )

