from app.models.telemetry import Telemetry
from app.extensions import db
from app.models.device import Device
from datetime import datetime,timezone

def get_all_telemetry():
    return Telemetry.query.group_by(
        Telemetry.id
    ).all()

def get_telemetry_by_id(telemery_id):
    return db.session.get(
        Telemetry,
        telemery_id
    )
def create_telemetry(
     device_id,
     timestamp,
     voltage=None,
     current=None,
     temprature=None,
     frequency=None,
     status="RUNNING"
    ):

    device_code = Device.query.filter_by(
        device_code=device_code
    ).first()

    if not device_code:
        return None,"Device is not found"

    telemetry=Telemetry(
        device_id=Telemetry.device_id,
        timestamp=Telemetry.timestamp,
        voltage=Telemetry.voltage,
        current=Telemetry.current,
        temprature=Telemetry.temprature,
        frequency=Telemetry.frequency,
        status=Telemetry.status
    )

    Device.status=status
    Device.last_seen=datetime.now(timezone.utc)

    db.session.add(telemetry)

    db.session.commit()

    return telemetry,None