from app.extensions import db
from app.models.device import Device

def get_all_device():
    return Device.query.group_by(
        Device.id
    ).all()

def get_device_by_id(device_id):
    return db.session.get(
        Device,
        device_id
    )

def create_device(
        device_code,
        device_name,
        device_type,
        location=False

):
    device=Device(
        device_code=device_code,
        device_name=device_name,
        device_type=device_type,
        location=location,
        status="OFFLINE"
    )

    db.session.add(device)
    db.session.commit()
    return device

   

