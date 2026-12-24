from app.models.user import User
from app.extensions import db
from app import create_app

app=create_app()

with app.app_context():
    user = User(
        username="arvind_operator",
        email="rsgis.arvind@gmail.com",
        role="OPERATOR"
    )
    user.set_password("arvind@123")

    db.session.add(user)
    db.session.commit()

    print("user created :", user.username)