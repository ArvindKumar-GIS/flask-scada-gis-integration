import json
from pathlib import Path

from joserfc.jwk import KeySet


BASE_DIR = Path(__file__).resolve().parent

JWKS_FILE = BASE_DIR / "jwks.json"


def load_jwks():

    with open(
        JWKS_FILE,
        "r"
    ) as file:

        data = json.load(file)

    return KeySet.import_key_set(data)