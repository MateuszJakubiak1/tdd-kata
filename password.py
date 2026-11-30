MIN_LENGHT = 8

def validate_password(password):
    errors = []

    if len(password) < MIN_LENGHT:
        errors.append("too short")

    return errors

def is_validate_password(password):
    pass
