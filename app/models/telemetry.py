from datetime import (datetime,timezone)
from app.extensions import db

class Telemetry(db.Model):
    __tablename__="telemetry"

    id=db.Column(
        db.Integer,
        primary_key=True
    )

    device_id=db.Column(
        db.String(100),
        db.ForeignKey("device.id"),
        nullable=False

    )

    timestamp=db.Column(
        db.DateTime(timezone=True),
        nullable=False
    )

    voltage=db.Column(
        db.Float,
        nullable=False
    )

    current=db.Column(
        db.Float,
        nullable=False
    )

    temprature=db.Column(
        db.Float,
        nullable=False
    )

    frequency=db.Column(
        db.Float,
        nullable=False
    )
    status=db.Column(
        db.String(100),
        nullable=False
    )

    created_at=db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda:datetime.now(timezone.utc)
    )

    device=db.relationship(
        "Device",
        backref=db.backref(
            "telemetry",
            lazy=True
        )
    )

    def __repr__(self):
        return f"<Telemetry" f"{self.device_id}>"