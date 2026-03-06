import subprocess
import os

def run_cmd(cmd):
    # Uses the subprocess module to run Linux commands
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def create_user_automated(username, password):
    # Check if the user already exists
    check = run_cmd(f"id {username}")
    if check.returncode == 0:
        print(f"User '{username}' already exists")
        return

    print(f"Step 1: Creating user '{username}' with home directory... ")
    # useradd -m creates the home directory automatically
    create = run_cmd(f"sudo useradd -m {username}")

    if create.returncode == 0:
        # Step 2: Set the password non-interactively
        print(f"Step 2: Setting password for '{username}'...")
        run_cmd(f"echo '{username}:{password}' | sudo chpasswd")

        # Step 3: Ensure correct ownership of the home directory 
        print(f"Step 3: Ensuring ownership of /home/{username}...")
        run_cmd(f"sudo chown {username}:{username} /home/{username}")
        
        print(f"✅ Success! User '{username}' created and configured. ")
    else:
        print(f"❌ Error: {create.stderr}")

if __name__ == "__main__":
    # Ensure you are running as a user with sudo privileges [cite: 11]
    create_user_automated("itachinael", "YourSecurePassword123")