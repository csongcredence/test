# Create README
cat > README.md << 'EOF'
# Test Repository

This repository is used for testing the AutoATO GitHub integration.

## Purpose
- Test GitHub webhook integration
- Verify code diff analysis
- Validate compliance scanning
EOF

# Create a simple Python file
cat > app.py << 'EOF'
"""
Sample application for testing AutoATO integration
"""

def hello_world():
    """Simple hello world function"""
    return "Hello, World!"

def add_numbers(a, b):
    """Add two numbers together"""
    return a + b

if __name__ == "__main__":
    print(hello_world())
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")
EOF

# Create a configuration file
cat > config.json << 'EOF'
{
  "application": "test-app",
  "version": "1.0.0",
  "environment": "development",
  "settings": {
    "debug": true,
    "log_level": "INFO",
    "max_connections": 10
  }
}
EOF