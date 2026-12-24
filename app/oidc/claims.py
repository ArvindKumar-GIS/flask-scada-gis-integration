from authlib.oidc.core import UserInfo

def generate_user_info(user,scope):
    user_info=UserInfo(
        sub=str(user.id),
        preferred_username=user.username,
        name=user.username,
        email=user.email,
        email_verified=False
    )

    if "profile" not in scope:
        user_info.pop("name",None)
        user_info.pop("preferred_username",None)

    if "email" not in scope:
        user_info.pop("email",None)
        user_info.pop("email_verified",None)

    return user_info
