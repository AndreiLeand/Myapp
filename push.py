import os
import subprocess

# -------- CONFIGURATION --------
repo_path = r"C:\Users\LAB3-StudentPC20\OneDrive\Documents\TkinterPrac"  # your local repo path
github_repo_url = "https://github.com/AndreiLeand/Myapp.git"
branch_name = "main"  # or 'master'

# -------- SCRIPT LOGIC --------
# Change directory to your local repo
os.chdir(repo_path)

# Ask user which file to push
file_to_push = input("Enter the file name to push (with extension): ").strip()

# Check if file exists
if not os.path.exists(file_to_push):
    print(f"Error: {file_to_push} does not exist in the repo folder.")
    exit()

# Stage the file
subprocess.run(["git", "add", file_to_push])

# Commit message (optional: include file name for tracking)
commit_message = input("Enter commit message (describe your changes): ").strip()
if commit_message == "":
    commit_message = f"Update {file_to_push}"

# Commit the file
subprocess.run(["git", "commit", "-m", commit_message])

# Push to GitHub
subprocess.run(["git", "push", github_repo_url, branch_name])

print(f"{file_to_push} pushed to GitHub successfully!")