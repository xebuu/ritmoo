import os
import sys

def get_app_data_dir(app_name: str) -> str:
    if sys.platform == "darwin":
        base_dir = os.path.expanduser("~/Library/Application Support")

    elif sys.platform == "win32":
        base_dir = os.path.expanduser("~\\AppData\\Roaming") or os.getenv("APPDATA")

    else:
        base_dir = os.path.expanduser("~/.local/share")
    
    path = os.path.join(base_dir, app_name)
    os.makedirs(path, exist_ok=True)
    return path