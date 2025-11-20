# Modify app.py to add authentication
cat > app.py << 'EOF'
"""
Sample application for testing AutoATO integration
"""

import hashlib

def hello_world():
    """Simple hello world function"""
    return "Hello, World!"

def add_numbers(a, b):
    """Add two numbers together"""
    return a + b

def authenticate_user(username, password):
    """
    Authenticate a user with username and password
    WARNING: This is a simple example - do not use in production!
    """
    # Hash the password (simplified example)
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    
    # Check against hardcoded credentials (BAD PRACTICE - for testing only)
    valid_users = {
        "admin": "8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918",
        "user": "04f8996da763b7a969b1028ee3007569eaf3a635486ddab211d512c85b9df8fb"
    }
    
    if username in valid_users and valid_users[username] == password_hash:
        return True
    return False

def get_user_role(username):
    """Get the role for a given username"""
    roles = {
        "admin": "administrator",
        "user": "standard_user"
    }
    return roles.get(username, "guest")

if __name__ == "__main__":
    print(hello_world())
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")
    
    # Test authentication
    if authenticate_user("admin", "admin"):
        print("Admin authenticated successfully")
        print(f"Role: {get_user_role('admin')}")
EOF