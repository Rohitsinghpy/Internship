import json
import os
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
DATA_FILE = "passwords.json"


# Generate encryption key
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as file:
        file.write(key)


# Load encryption key
def load_key():
    if not os.path.exists(KEY_FILE):
        generate_key()

    with open(KEY_FILE, "rb") as file:
        return file.read()


# Encrypt password
def encrypt_password(password):
    key = load_key()
    f = Fernet(key)
    return f.encrypt(password.encode()).decode()


# Decrypt password
def decrypt_password(encrypted_password):
    key = load_key()
    f = Fernet(key)
    return f.decrypt(encrypted_password.encode()).decode()


# Load saved passwords
def load_passwords():
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r") as file:
        return json.load(file)


# Save passwords
def save_passwords(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# Add new password
def add_password():
    website = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    encrypted = encrypt_password(password)

    data = load_passwords()
    data[website] = {
        "username": username,
        "password": encrypted
    }

    save_passwords(data)
    print("\nPassword saved successfully!")


# View password
def view_password():
    website = input("Enter website: ")

    data = load_passwords()

    if website in data:
        username = data[website]["username"]
        encrypted = data[website]["password"]
        password = decrypt_password(encrypted)

        print("\nWebsite :", website)
        print("Username:", username)
        print("Password:", password)
    else:
        print("\nNo password found.")


# Delete password
def delete_password():
    website = input("Enter website to delete: ")

    data = load_passwords()

    if website in data:
        del data[website]
        save_passwords(data)
        print("\nPassword deleted successfully.")
    else:
        print("\nWebsite not found.")


# Main menu
while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Password")
    print("3. Delete Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_password()

    elif choice == "2":
        view_password()

    elif choice == "3":
        delete_password()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")