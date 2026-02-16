def login(username, password):
    # Simple mock authentication
    stored_user = "admin"
    stored_pass = "password123"

    if username == stored_user and password == stored_pass:
        print("Login Successful!")
        return True
    else:
        print("Invalid Credentials.")
        return False

# Example usage
if __name__ == "__main__":
    login("admin", "password123")