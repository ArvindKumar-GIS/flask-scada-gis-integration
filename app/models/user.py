from app.extensions import db
from datetime import datetime,timezone,timedelta
from werkzeug.security import check_password_hash,generate_password_hash

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key = True
    )

    username = db.Column(
        db.String(100),
        nullable = False,
        unique = True
    )

    password_hash=db.Column(
        db.String(255),
        nullable =False
    )

    email = db.Column(
        db.String(100),
        nullable = False,
        unique = True
    )

    role = db.Column(
        db.String(100),
        nullable = False,
        default = "user" 
    )

    is_active = db.Column(
        db.Boolean,
        nullable = False,
        default=True
    )

    created_at= db.Column(
        db.DateTime(timezone=True),
        default = lambda:datetime.now(timezone.utc)
    )

    def set_password(self,password):
        self.password_hash = generate_password_hash(password)

    def check_password(self,password):
        return check_password_hash(self.password_hash,password)
    def __repr__(self):
        return f"<User {self.username}>"


