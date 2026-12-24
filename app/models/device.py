from datetime import (datetime,timezone)
from app.extensions import db

class Device(db.Model):
    __tablename__="devices"

    id=db.Column(
        db.Integer,
        primary_key=True
    )

    device_code=db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )

    device_name=db.Column(
        db.String(200),
        nullable=False,

    )

    device_typq=db.Column(
        db.String(100),
        nullable=False
    )

    location=db.Column(
        db.String(200),
        nullable=True

    )

    status=db.Column(
        db.String(50),
        nullable=False,
        default="offline"
    )

    last_seen=db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    created_at=db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda:datetime.now(timezone.utc)
    )

    def __repr__(self):
        return(
            f"<device" f"{self.device_code}>"
        )
    