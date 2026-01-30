import argparse
import subprocess
import os

def run_git_command(command, repo_path="."):
    """
    Runs a Git command in the specified repository path.
    """
    try:
        result = subprocess.run(
            command,
            cwd=repo_path,
            check=True,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        if result.stderr:
            print(f"Error: {result.stderr}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Command failed with error: {e}")
        print(f"Stderr: {e.stderr}")
        return False
    except FileNotFoundError:
        print("Git command not found. Make sure Git is installed and in your PATH.")
        return False

def init_repo(repo_path):
    """
    Initializes a new Git repository.
    """
    print(f"Initializing repository at {repo_path}")
    return run_git_command(["git", "init"], repo_path)

def clone_repo(repo_url, repo_path):
    """
    Clones a Git repository from a URL.
    """
    print(f"Cloning repository from {repo_url} to {repo_path}")
    return run_git_command(["git", "clone", repo_url, repo_path])

def add_files(repo_path, files):
    """
    Adds files to the staging area.
    """
    print(f"Adding files {files} to the staging area in {repo_path}")
    return run_git_command(["git", "add"] + files, repo_path)

def commit_changes(repo_path, message):
    """
    Commits changes to the repository.
    """
    print(f"Committing changes with message: {message} in {repo_path}")
    return run_git_command(["git", "commit", "-m", message], repo_path)

def push_changes(repo_path, remote="origin", branch="main"):
    """
    Pushes changes to a remote repository.
    """
    print(f"Pushing changes to {remote}/{branch} in {repo_path}")
    return run_git_command(["git", "push", remote, branch], repo_path)

def pull_changes(repo_path, remote="origin", branch="main"):
    """
    Pulls changes from a remote repository.
    """
    print(f"Pulling changes from {remote}/{branch} in {repo_path}")
    return run_git_command(["git", "pull", remote, branch], repo_path)

def create_branch(repo_path, branch_name):
    """
    Creates a new branch.
    """
    print(f"Creating branch {branch_name} in {repo_path}")
    if run_git_command(["git", "branch", branch_name], repo_path):
        print(f"Switching to branch {branch_name}")
        return run_git_command(["git", "checkout", branch_name], repo_path)
    return False

def check_status(repo_path):
    """
    Checks the status of the repository.
    """
    print(f"Checking status in {repo_path}")
    return run_git_command(["git", "status"], repo_path)

def generate_readme(script_name):
  """Generates a README.md file."""
  readme_content = f"""
# Git Repository Manager

This script provides a command-line interface for managing Git repositories.

## Usage

```bash
python {script_name} <command> [options]
```

### Commands

*   `init` - Initializes a new Git repository.
    *   `--path` (optional): The path to initialize the repository (default: current directory).
*   `clone` - Clones an existing Git repository.
    *   `--url` (required): The URL of the repository to clone.
    *   `--path` (required): The path to clone the repository to.
*   `add` - Adds files to the staging area.
    *   `--path` (optional): The path to the repository (default: current directory).
    *   `files` (required):  A list of files to add.
*   `commit` - Commits changes to the repository.
    *   `--path` (optional): The path to the repository (default: current directory).
    *   `--message` (required): The commit message.
*   `push` - Pushes changes to a remote repository.
    *   `--path` (optional): The path to the repository (default: current directory).
    *   `--remote` (optional): The remote to push to (default: origin).
    *   `--branch` (optional): The branch to push (default: main).
*   `pull` - Pulls changes from a remote repository.
    *   `--path` (optional): The path to the repository (default: current directory).
    *   `--remote` (optional): The remote to pull from (default: origin).
    *   `--branch` (optional): The branch to pull (default: main).
*   `branch` - Creates a new branch.
    *   `--path` (optional): The path to the repository (default: current directory).
    *   `--name` (required): The name of the new branch.
*   `status` - Checks the status of the repository.
    *   `--path` (optional): The path to the repository (default: current directory).

### Examples

```bash
python {script_name} init --path my_repo
python {script_name} clone --url https://github.com/example/my_repo.git --path my_repo
python {script_name} add --path my_repo file1.txt file2.txt
python {script_name} commit --path my_repo --message "Initial commit"
python {script_name} push --path my_repo --remote origin --branch main
python {script_name} pull --path my_repo --remote origin --branch main
python {script_name} branch --path my_repo --name develop
python {script_name} status --path my_repo
```
"""
  with open("README.md", "w") as f:
    f.write(readme_content)
  print("README.md file generated.")


def main():
    parser = argparse.ArgumentParser(description="Git Repository Manager")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Init command
    init_parser = subparsers.add_parser("init", help="Initialize a new Git repository")
    init_parser.add_argument("--path", default=".", help="The path to initialize the repository (default: current directory)")

    # Clone command
    clone_parser = subparsers.add_parser("clone", help="Clone an existing Git repository")
    clone_parser.add_argument("--url", required=True, help="The URL of the repository to clone")
    clone_parser.add_argument("--path", required=True, help="The path to clone the repository to")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add files to the staging area")
    add_parser.add_argument("--path", default=".", help="The path to the repository (default: current directory)")
    add_parser.add_argument("files", nargs="+", help="A list of files to add")

    # Commit command
    commit_parser = subparsers.add_parser("commit", help="Commit changes to the repository")
    commit_parser.add_argument("--path", default=".", help="The path to the repository (default: current directory)")
    commit_parser.add_argument("--message", required=True, help="The commit message")

    # Push command
    push_parser = subparsers.add_parser("push", help="Push changes to a remote repository")
    push_parser.add_argument("--path", default=".", help="The path to the repository (default: current directory)")
    push_parser.add_argument("--remote", default="origin", help="The remote to push to (default: origin)")
    push_parser.add_argument("--branch", default="main", help="The branch to push (default: main)")

    # Pull command
    pull_parser = subparsers.add_parser("pull", help="Pull changes from a remote repository")
    pull_parser.add_argument("--path", default=".", help="The path to the repository (default: current directory)")
    pull_parser.add_argument("--remote", default="origin", help="The remote to pull from (default: origin)")
    pull_parser.add_argument("--branch", default="main", help="The branch to pull (default: main)")

    # Branch command
    branch_parser = subparsers.add_parser("branch", help="Create a new branch")
    branch_parser.add_argument("--path", default=".", help="The path to the repository (default: current directory)")
    branch_parser.add_argument("--name", required=True, help="The name of the new branch")

    # Status command
    status_parser = subparsers.add_parser("status", help="Check the status of the repository")
    status_parser.add_argument("--path", default=".", help="The path to the repository (default: current directory)")


    args = parser.parse_args()

    if args.command == "init":
        init_repo(args.path)
    elif args.command == "clone":
        clone_repo(args.url, args.path)
    elif args.command == "add":
        add_files(args.path, args.files)
    elif args.command == "commit":
        commit_changes(args.path, args.message)
    elif args.command == "push":
        push_changes(args.path, args.remote, args.branch)
    elif args.command == "pull":
        pull_changes(args.path, args.remote, args.branch)
    elif args.command == "branch":
        create_branch(args.path, args.name)
    elif args.command == "status":
        check_status(args.path)
    else:
        parser.print_help()

    generate_readme(os.path.basename(__file__))

if __name__ == "__main__":
    main()
