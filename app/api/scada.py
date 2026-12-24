from app.extensions import db

from flask import (
    request,
    jsonify,
    Blueprint
)

from datetime import (
    datetime,
    timezone
)

from authlib.integrations.flask_oauth2 import current_token

from app.services.device_service import (
    
    create_device
)

from app.services.telemetry_services import (
    
    create_telemetry
)

from app.models.device import Device
from app.models.telemetry import Telemetry

from app.api.protection import require_oauth


scada_bp = Blueprint(
    "scada",
    __name__,
    url_prefix="/api"
)


# =========================================================
# GET ALL DEVICES
# =========================================================

@scada_bp.route(
    "/devices",
    methods=["GET"]
)
@require_oauth(["device:read"])
def get_devices():

    devices = Device.query.order_by(
        Device.id
    ).all()

    result = []

    for device in devices:

        result.append({

            "id": device.id,

            "device_code":
                device.device_code,

            "device_name":
                device.device_name,

            "device_type":
                device.device_type,

            "location":
                device.location,

            "status":
                device.status,

            "last_seen":
                (
                    device.last_seen.isoformat()
                    if device.last_seen
                    else None
                )
        })

    return jsonify({

        "count":
            len(result),

        "devices":
            result
    })


# =========================================================
# GET DEVICE BY ID
# =========================================================

@scada_bp.route(
    "/devices/<int:device_id>",
    methods=["GET"]
)
@require_oauth(["device:read"])
def get_device(device_id):

    device = db.session.get(
        Device,
        device_id
    )

    if not device:

        return jsonify({
            "error": "device not found"
        }), 404

    return jsonify({

        "id":
            device.id,

        "device_code":
            device.device_code,

        "device_name":
            device.device_name,

        "device_type":
            device.device_type,

        "location":
            device.location,

        "status":
            device.status,

        "last_seen":
            (
                device.last_seen.isoformat()
                if device.last_seen
                else None
            )
    })


# =========================================================
# GET TELEMETRY
# =========================================================

@scada_bp.route(
    "/telemetry",
    methods=["GET"]
)
@require_oauth(["telemetry:read"])
def get_telemetry():

    # Example:
    # /api/telemetry?device_code=PLC001

    device_code = request.args.get(
        "device_code"
    )

    query = Telemetry.query

    if device_code:

        query = query.join(
            Device
        ).filter(
            Device.device_code == device_code
        )

    records = query.order_by(
        Telemetry.timestamp.desc()
    ).limit(100).all()

    result = []

    for item in records:

        result.append({

            "id":
                item.id,

            "device_code":
                item.device.device_code,

            "timestamp":
                item.timestamp.isoformat(),

            "voltage":
                item.voltage,

            "current":
                item.current,

            "temperature":
                item.temperature,

            "frequency":
                item.frequency,

            "status":
                item.status
        })

    return jsonify({

        "count":
            len(result),

        "telemetry":
            result
    })


# =========================================================
# RECEIVE TELEMETRY
# =========================================================

@scada_bp.route(
    "/telemetry",
    methods=["POST"]
)
@require_oauth(["telemetry:create"])
def receive_telemetry():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "JSON body required"
        }), 400

    device_code = data.get(
        "device_code"
    )

    if not device_code:

        return jsonify({
            "error": "device_code is required"
        }), 400

    timestamp_value = data.get(
        "timestamp"
    )

    if timestamp_value:

        try:

            timestamp = datetime.fromisoformat(
                timestamp_value.replace(
                    "Z",
                    "+00:00"
                )
            )

        except ValueError:

            return jsonify({
                "error": "invalid timestamp"
            }), 400

    else:

        timestamp = datetime.now(
            timezone.utc
        )

    telemetry, error = create_telemetry(

        device_code=device_code,

        timestamp=timestamp,

        voltage=data.get(
            "voltage"
        ),

        current=data.get(
            "current"
        ),

        temperature=data.get(
            "temperature"
        ),

        frequency=data.get(
            "frequency"
        ),

        status=data.get(
            "status",
            "RUNNING"
        )
    )

    if error:

        return jsonify({
            "error": error
        }), 404

    return jsonify({

        "message":
            "Telemetry received",

        "telemetry_id":
            telemetry.id,

        "device_code":
            device_code,

        "timestamp":
            telemetry.timestamp.isoformat(),

        "status":
            telemetry.status
    }), 201


# =========================================================
# CURRENT TOKEN / USER INFORMATION
# =========================================================

@scada_bp.route(
    "/me",
    methods=["GET"]
)
@require_oauth()
def current_user_info():

    return jsonify({

        "token_user_id":
            current_token.user_id,

        "client_id":
            current_token.client_id,

        "scope":
            current_token.scope
    })


# =========================================================
# CREATE DEVICE
# =========================================================

@scada_bp.route(
    "/devices",
    methods=["POST"]
)
@require_oauth(["device:write"])
def add_device():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "JSON body required"
        }), 400

    device_code = data.get(
        "device_code"
    )

    device_name = data.get(
        "device_name"
    )

    device_type = data.get(
        "device_type"
    )

    if not device_code:

        return jsonify({
            "error": "device_code is required"
        }), 400

    if not device_name:

        return jsonify({
            "error": "device_name is required"
        }), 400

    if not device_type:

        return jsonify({
            "error": "device_type is required"
        }), 400

    device = create_device(

        device_code=device_code,

        device_name=device_name,

        device_type=device_type,

        location=data.get(
            "location"
        )
    )

    return jsonify({

        "id":
            device.id,

        "device_code":
            device.device_code,

        "device_name":
            device.device_name,

        "status":
            device.status

    }), 201