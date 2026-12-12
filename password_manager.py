import random
import string

passwords = {}

# Load existing passwords from file

def load_passwords():
    try:
        with open("passwords.txt", "r") as file:
            for line in file:
                data = line.strip().split(":")

                if len(data) == 3:
                    website, username, password = data
                    passwords[website] = [username, password]

    except FileNotFoundError:
        pass


# Save passwords into file

def save_passwords():
    with open("passwords.txt", "w") as file:
        for website, details in passwords.items():
            username, password = details
            file.write(f"{website}:{username}:{password}\n")


# Save new password

def save_password():
    website = input("Enter website name: ").lower()

    if website in passwords:
        print("Website already exists!")
        return

    username = input("Enter username: ")
    password = input("Enter password: ")

    passwords[website] = [username, password]

    save_passwords()

    print("Password saved successfully!")


# View all saved websites

def view_passwords():

    if not passwords:
        print("No passwords saved yet!")
        return

    print("\n----- SAVED WEBSITES -----")

    for website in passwords:
        print("Website:", website)


# Generate custom password

def generate_password():

    try:
        length = int(input("Enter password length (8-32): "))

        if length < 8 or length > 32:
            print("Please enter length between 8 and 32!")
            return

        characters = (
            string.ascii_letters +
            string.digits +
            "!@#$%^&*"
        )

        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("Generated Password:", password)

    except ValueError:
        print("Please enter a valid number!")


# Search password

def search_password():

    website = input("Enter website name: ").lower()

    if website in passwords:

        print("\nWebsite:", website)
        print("Username:", passwords[website][0])
        print("Password:", passwords[website][1])

    else:
        print("Website not found!")


# Update existing password

def update_password():

    website = input("Enter website name: ").lower()

    if website in passwords:

        print("Current username:", passwords[website][0])

        new_username = input(
            "Enter new username (press Enter to keep old): "
        )

        if new_username:
            passwords[website][0] = new_username

        new_password = input("Enter new password: ")

        if new_password:
            passwords[website][1] = new_password

        save_passwords()

        print("Password updated successfully!")

    else:
        print("Website not found!")


# Delete password

def delete_password():

    website = input("Enter website name: ").lower()

    if website in passwords:

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":

            del passwords[website]

            save_passwords()

            print("Password deleted successfully!")

        else:
            print("Delete cancelled!")

    else:
        print("Website not found!")


# Check password strength

def check_password_strength():

    password = input("Enter password to check: ")

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        print("Password Strength: WEAK")

    elif score <= 4:
        print("Password Strength: MEDIUM")

    else:
        print("Password Strength: STRONG")


# Main program

load_passwords()

while True:

    print("\n================================")
    print("     PERSONAL PASSWORD MANAGER")
    print("================================")

    print("1. Save Password")
    print("2. View Saved Websites")
    print("3. Generate Custom Password")
    print("4. Search Password")
    print("5. Update Password")
    print("6. Delete Password")
    print("7. Check Password Strength")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        save_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        generate_password()

    elif choice == "4":
        search_password()

    elif choice == "5":
        update_password()

    elif choice == "6":
        delete_password()

    elif choice == "7":
        check_password_strength()

    elif choice == "8":
        print("Thank you for using Password Manager!")
        break

    else:
        print("Invalid choice! Please try again.")
