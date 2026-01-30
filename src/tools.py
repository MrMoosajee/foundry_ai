import os
import subprocess
from crewai_tools import tool

WORKSPACE_DIR = os.path.abspath("./workspace")
if not os.path.exists(WORKSPACE_DIR):
    os.makedirs(WORKSPACE_DIR)

@tool
def file_write_tool(filename: str, content: str) -> str:
    """Writes content to a file in the workspace directory."""
    try:
        if ".." in filename or filename.startswith("/"):
            return "❌ Error: Access denied."
        full_path = os.path.join(WORKSPACE_DIR, filename)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"✅ Success: File written to {full_path}"
    except Exception as e:
        return f"❌ Error: {e}"

@tool
def file_read_tool(filename: str) -> str:
    """Reads content from the workspace directory."""
    try:
        full_path = os.path.join(WORKSPACE_DIR, filename)
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"❌ Error: {e}"

@tool
def shell_execution_tool(command: str) -> str:
    """Executes a shell command inside the workspace sandbox."""
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, timeout=15, cwd=WORKSPACE_DIR
        )
        return result.stdout if result.stdout else f"✅ Done. Err: {result.stderr}"
    except Exception as e:
        return f"❌ Error: {e}"
