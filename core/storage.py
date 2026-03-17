import os
import json

USERS_FILE = "data/users.json"
VAULT_FILE = "data/vault_data.json"

def ensure_data_files():
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f, indent=4)

    if not os.path.exists(VAULT_FILE):
        with open(VAULT_FILE, "w") as f:
            json.dump({}, f, indent=4)

def load_json(path):
    ensure_data_files()
    with open(path, "r") as f:
        return json.load(f)

def save_json(path, data):
    ensure_data_files()
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def load_users():
    return load_json(USERS_FILE)

def save_users(data):
    save_json(USERS_FILE, data)

def load_vault():
    return load_json(VAULT_FILE)

def save_vault(data):
    save_json(VAULT_FILE, data)