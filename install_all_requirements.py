import os
import subprocess
import sys

# Installs all requirements, from root to game-specific reqs.
# Should work on mac/windows/linux :)

def install_requirements(file_path):
    print(f"Installing requirements from: {file_path}")

    if sys.platform.startswith("linux"):
        cmd = ["pip", "install", "--break-system-packages", "-r", file_path]
    else:
        cmd = ["pip", "install", "-r", file_path]

    try:
        subprocess.check_call(cmd)
    except subprocess.CalledProcessError:
        print(f"Failed to install {file_path}. Continuing with next files...")

root_requirements = "requirements.txt"
if os.path.exists(root_requirements):
    install_requirements(root_requirements)
else:
    print("No root requirements.txt found.")

games_dir = "games"
if not os.path.exists(games_dir):
    print(f"No '{games_dir}' folder found. Skipping game requirements.")
else:
    for dirpath, _, filenames in os.walk(games_dir):
        if "requirements.txt" in filenames:
            req_path = os.path.join(dirpath, "requirements.txt")
            install_requirements(req_path)

print("All requirements processed.")
