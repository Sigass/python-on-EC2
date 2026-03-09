import subprocess
import os

def create_user(username):
    # 1. Check if user already exists 
    check_user = subprocess.run(["id", username], capture_output=True, text=True)
    if check_user.returncode == 0:
        print(f"User {username} already exists.")
        return

    print(f"Creating user {username}...")
    
    # 2. Run useradd with sudo [cite: 13, 21]
    # -m ensures the home directory /home/username is created 
    try:
        subprocess.run(["sudo", "useradd", "-m", username], check=True)
        print(f"User {username} created successfully.")

        # 3. Ensure correct ownership [cite: 9, 16]
        # useradd -m usually sets ownership, but this ensures it per the task
        subprocess.run(["sudo", "chown", f"{username}:{username}", f"/home/{username}"], check=True)
        print(f"Ownership set for /home/{username}.")

    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Choose your user name 
    create_user("itachinael")