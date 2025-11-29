import secrets

def rand_char(type):
    if type == "1":
        return secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    elif type == "2":
        return secrets.choice("abcdefghijklmnopqrstuvwxyz")
    elif type == "3":
        return secrets.choice("0123456789")
    else:
        return secrets.choice("!@#$%^&*()-_=+[]{};:,.<>?/")