users = {}


def signup():
	print("\n===== SIGN UP =====")

	username = input("Enter username: ")
	email = input("Enter email: ")
	password = input("Enter password: ")

	if username in users:
		print("Username already exists! Try another username.")
		return

	users[username] = {
		"email": email,
		"password": password,
	}

	print("\nRegistration successful!")
	print("You can now sign in.")


def signin():
	print("\n===== SIGN IN =====")

	username = input("Enter username: ")

	if username not in users:
		print("User not found! Please sign up first.")
		return

	attempts = 3
	while attempts > 0:
		password = input("Enter password: ")

		if users[username]["password"] == password:
			print("\nLogin successful!")
			print(f"Welcome, {username}!")

			print("\n===== USER DASHBOARD =====")
			print("Username:", username)
			print("Email:", users[username]["email"])
			print("Status: Logged In")
			return

		attempts -= 1
		print("\nYour password is wrong!")

		if attempts > 0:
			print(f"Please retry. Attempts remaining: {attempts}")
		else:
			print("Maximum attempts reached. Please try again later.")


def main():
	while True:
		print("\n===== LOGIN DASHBOARD =====")
		print("1. Sign Up")
		print("2. Sign In")
		print("3. Exit")

		choice = input("\nEnter your choice: ")

		if choice == "1":
			signup()
		elif choice == "2":
			signin()
		elif choice == "3":
			print("Thank you for visiting!")
			break
		else:
			print("Invalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
	main()
