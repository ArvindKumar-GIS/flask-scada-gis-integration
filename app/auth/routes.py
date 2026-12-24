from flask import (Blueprint,request,redirect,render_template_string,session)
from app.auth.server import  authorization_server
from app.models.user import User

auth_bp=Blueprint(
    "auth",
    __name__
)

@auth_bp.route("/authorize",methods=["GET","POST"])
def authorize():
    if request.method=="GET":
        return render_template_string(
            """
                <h2>SCADA Authorization Server</h2>
                <form method="POST">
                    <label>username:</label>
                    <input type="text" name="username" required>

                    <br>
                    <br>
                    <label>password:</label>
                    <input type="password" name="password" required>

                    <br>
                    <br>
                    <button type="submit">Login</button>
                </form>
            """
            
        )

    username = request.form.get("username")
    password = request.form.get("password")
    user = User.query.filter_by(
        username=username
    ).first()

    if not user:
        return "Invalid username or password",401
    if not user.check_password(password):
        return "Invalid username or password",401
    if not user.is_active:
        return "user is Inactive",403

    session["user_id"]=user.id
    grant_user=user

    return authorization_server.create_authorization_response(
        request=request,
        grant_user=grant_user
    )

@auth_bp.route("/token",methods=["POST"])
def issue_token():
    return authorization_server.create_token_response(
        request=request
    )

        