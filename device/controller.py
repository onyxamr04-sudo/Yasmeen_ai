import subprocess
import shutil

def open_url(url: str) -> str:
    if shutil.which("termux-open-url"):
        subprocess.run(["termux-open-url", url], check=False)
        return f"Opened URL: {url}"
    return f"termux-open-url not found. URL ready: {url}"

def open_app_intent(package_name: str) -> str:
    if shutil.which("am"):
        subprocess.run(
            ["am", "start", "-a", "android.intent.action.MAIN", "-p", package_name],
            check=False,
        )
        return f"Attempted to launch package: {package_name}"
    return f"Android 'am' command not available for: {package_name}"

def run_device_action(action: str, target: str = "") -> str:
    action = action.strip().lower()
    if action == "open_url" and target:
        return open_url(target)
    if action == "open_app" and target:
        return open_app_intent(target)
    return f"Unsupported or incomplete action: {action} ({target})"
