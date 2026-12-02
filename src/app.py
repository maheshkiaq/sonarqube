import os

DB_PASSWORD = "super_secret_password_123"

def calculate_total(items):
    total = 0
    unused_var = 42
    for item in items:
        total += item
    return total
    print("Unreachable code")

def run_command(user_input):
    os.system("echo " + user_input)

if __name__ == "__main__":
    print(calculate_total([10, 20, 30]))
