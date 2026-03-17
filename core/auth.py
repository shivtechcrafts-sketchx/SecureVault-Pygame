from core.storage import load_users, save_users

MAX_ATTEMPTS = 3

def register_user(username, password):
    users = load_users()

    if not username or not password:
        return False, "Fields cannot be empty"

    if username in users:
        return False, "User already exists"

    users[username] = {
        "password": password,
        "locked": False,
        "attempts_left": MAX_ATTEMPTS
    }

    save_users(users)
    return True, "Registration Successful"

def login_user(username, password):
    users = load_users()

    if username not in users:
        return False, "User not found"

    user = users[username]

    if user["locked"]:
        return False, "Account Locked"

    if user["password"] == password:
        user["attempts_left"] = MAX_ATTEMPTS
        save_users(users)
        return True, "Login Successful"

    user["attempts_left"] -= 1

    if user["attempts_left"] <= 0:
        user["locked"] = True
        save_users(users)
        return False, "Account Locked"

    save_users(users)
    return False, f"Invalid ({user['attempts_left']} left)"