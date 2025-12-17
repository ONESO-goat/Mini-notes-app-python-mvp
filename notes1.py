import json

# ------------------ LOAD DATA ------------------

try:
    with open("the_users.json", "r") as f:
        the_users = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    the_users = {}

try:
    with open("the_notes_from_the_users.json", "r") as f:
        the_notes = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    the_notes = {}

# ------------------------------------------------

specialcharacters = "!@#$%^&*()_+-=;\":<>?[]'{}|"

# ------------------------------------------------
# SIGN UP
# ------------------------------------------------
def sign_up():
    while True:
        username = input("Create a username:\n")

        if username.isdigit():
            print("Usernames cannot be only numbers.")
            continue

        if username in the_users:
            print("That username already exists.")
            continue

        # password
        while True:
            password = input("Create a password:\n")

            if len(password) < 8:
                print("Password must be 8 characters or more.")
            elif not any(ch in specialcharacters for ch in password):
                print("Password must contain at least 1 special character.")
            else:
                break

        # save user
        the_users[username] = password
        with open("the_users.json", "w") as f:
            json.dump(the_users, f)

        # create empty notes for user (9 notes)
        the_notes[username] = {str(i): "" for i in range(1, 10)}
        with open("the_notes_from_the_users.json", "w") as f:
            json.dump(the_notes, f)

        print(f"Account created! Welcome {username}!")
        return username

# ------------------------------------------------
# LOGIN
# ------------------------------------------------
def log_in():
    attempts = 0
    max_attempts = 6

    while True:
        username = input("Username:\n")

        if username not in the_users:
            print("No such user. Try again or make an account.")
            continue

        while True:
            password = input("Password:\n")

            if password == the_users[username]:
                print(f"Welcome back {username}!")
                return username

            else:
                attempts += 1
                print("Incorrect password.")

                if attempts >= max_attempts:
                    print("Too many attempts. Try again later.")
                    return None

# ------------------------------------------------
# NOTES MENU
# ------------------------------------------------
def notes_menu(username):
    while True:
        print("\nYour notes:")
        for i in range(1, 10):
            text = the_notes[username][str(i)]
            preview = text[:20] + ("..." if len(text) > 20 else "")
            print(f"{i}. {preview if preview else '[EMPTY]'}")

        print("\nPick a note number (1-9) or type 'exit' to log out.")
        choice = input("Choice: ")

        if choice.lower() == "exit":
            return

        if choice not in [str(i) for i in range(1, 10)]:
            print("Invalid choice.")
            continue

        edit_note(username, choice)

# ------------------------------------------------
# EDIT A NOTE
# ------------------------------------------------
def edit_note(username, note_number):
    print("\nEnter your note. Press ENTER on an empty line to save.\n")

    new_text = input()

    # Save note
    the_notes[username][note_number] = new_text

    with open("the_notes_from_the_users.json", "w") as f:
        json.dump(the_notes, f)

    print("Note saved!")

# ------------------------------------------------
# MAIN MENU
# ------------------------------------------------
def main():
    while True:
        print("\n--- NOTES APP ---")
        print("1. Log in")
        print("2. Sign up")

        choice = input("Choice: ")

        if choice == "1":
            username = log_in()
            if username:
                notes_menu(username)

        elif choice == "2":
            username = sign_up()
            notes_menu(username)

        else:
            print("Invalid choice.")

main()
