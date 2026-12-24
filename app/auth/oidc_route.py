from flask import (
    Blueprint,
    jsonify
)

from authlib.integrations.flask_oauth2 import (
    current_token
)

from app.api.protection import (
    require_oauth
)

from app.models.user import User

from app.extensions import db


oidc_bp = Blueprint(
    "oidc",
    __name__
)


@oidc_bp.route(
    "/.well-known/openid-configuration"
)
def discovery():

    return jsonify({

        "issuer":
            "http://127.0.0.1:5000",

        "authorization_endpoint":
            "http://127.0.0.1:5000/oauth/authorize",

        "token_endpoint":
            "http://127.0.0.1:5000/oauth/token",

        "userinfo_endpoint":
            "http://127.0.0.1:5000/oauth/userinfo",

        "jwks_uri":
            "http://127.0.0.1:5000/.well-known/jwks.json",

        "response_types_supported": [
            "code"
        ],

        "subject_types_supported": [
            "public"
        ],

        "scopes_supported": [
            "openid",
            "profile",
            "email",
            "device:read",
            "device:write",
            "telemetry:read",
            "telemetry:write",
            "alarm:read",
            "alram:write",
            "gis:read",
            "gis:update"
                ],

        "id_token_signing_alg_values_supported": [
            "RS256"
        ]
    })


@oidc_bp.route(
    "/.well-known/jwks.json"
)
def jwks():

    from app.oidc.keys import load_jwks

    key_set = load_jwks()

    return jsonify(
        key_set.as_dict()
    )


@oidc_bp.route(
    "/oauth/userinfo"
)
@require_oauth()
def userinfo():

    user = db.session.get(
        User,
        current_token.user_id
    )

    if not user:

        return jsonify({
            "error": "user_not_found"
        }), 404

    return jsonify({

        "sub": str(user.id),

        "preferred_username":
            user.username,

        "name":
            user.username,

        "email":
            user.email,

        "email_verified":
            False
    })