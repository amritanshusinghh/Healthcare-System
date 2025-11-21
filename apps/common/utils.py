"""
Common utilities used across apps.
Add more helpers here as you need them.
"""

def get_user_email(user):
    try:
        return user.email
    except AttributeError:
        return None
