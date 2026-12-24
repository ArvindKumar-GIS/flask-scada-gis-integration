import base64
import hashlib
import secrets
import urllib.parse

import requests


AUTHORIZATION_ENDPOINT = (
    "http://127.0.0.1:5000/oauth/authorize"
)

TOKEN_ENDPOINT = (
    "http://127.0.0.1:5000/oauth/token"
)

CLIENT_ID = "scada-react"

REDIRECT_URI = (
    "http://127.0.0.1:5173/callback"
)


def create_code_verifier():

    return (
        base64.urlsafe_b64encode(
            secrets.token_bytes(32)
        )
        .rstrip(b"=")
        .decode("ascii")
    )


def create_code_challenge(
    code_verifier
):

    digest = hashlib.sha256(
        code_verifier.encode("ascii")
    ).digest()

    return (
        base64.urlsafe_b64encode(
            digest
        )
        .rstrip(b"=")
        .decode("ascii")
    )


code_verifier = create_code_verifier()

code_challenge = create_code_challenge(
    code_verifier
)


print()
print("CODE VERIFIER:")
print(code_verifier)

print()
print("CODE CHALLENGE:")
print(code_challenge)

params = {
    "response_type": "code",

    "client_id": CLIENT_ID,

    "redirect_uri": REDIRECT_URI,

    "scope": "openid profile email",

    "code_challenge": code_challenge,

    "code_challenge_method": "S256"
}


authorization_url = (
    AUTHORIZATION_ENDPOINT
    + "?"
    + urllib.parse.urlencode(params)
)


print()
print("AUTHORIZATION URL:")
print(authorization_url)

authorization_code = input(
    "\nEnter authorization code: "
).strip()


token_response = requests.post(
    TOKEN_ENDPOINT,
    data={
        "grant_type": "authorization_code",

        "code": authorization_code,

        "redirect_uri": REDIRECT_URI,

        "client_id": CLIENT_ID,

        "code_verifier": code_verifier
    }
)


print()
print("TOKEN RESPONSE:")
print(token_response.status_code)
print(token_response.text)