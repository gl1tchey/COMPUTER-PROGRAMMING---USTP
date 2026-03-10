users = []


def show_users():
    if not users:
        print("No users found.")
        return

    print("\nUsers:")
    for i, user in enumerate(users, start=1):
        print(f"{i}. {user}")


def add_user():
    name = input("Enter new user name: ").strip()

    if not name:
        print("User name cannot be empty.")
        return

    users.append(name)
    print("User added.")


def get_user_index():
    if not users:
        print("No users available.")
        return None

    show_users()

    while True:
        try:
            index = int(input("Select user number: ")) - 1
            if 0 <= index < len(users):
                return index
            print("Invalid user number.")
        except ValueError:
            print("Please enter a valid number.")


def update_user():
    index = get_user_index()
    if index is None:
        return

    new_name = input("Enter new name: ").strip()

    if not new_name:
        print("User name cannot be empty.")
        return

    users[index] = new_name
    print("User updated.")


def delete_user():
    index = get_user_index()
    if index is None:
        return

    users.pop(index)
    print("User deleted.")


MENU = {
    "1": ("Show Users", show_users),
    "2": ("Add User", add_user),
    "3": ("Update User", update_user),
    "4": ("Delete User", delete_user),
}


def get_choice():
    print("\nUser Management System")

    for key, (name, _) in MENU.items():
        print(f"{key}. {name}")
    print("5. Exit")

    while True:
        choice = input("Enter choice: ")
        if choice in MENU or choice == "5":
            return choice
        print("Invalid selection.")


def main():
    while True:
        choice = get_choice()

        if choice == "5":
            break

        action = MENU[choice][1]
        action()


if __name__ == "__main__":
    main()