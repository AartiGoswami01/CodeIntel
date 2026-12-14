import os
import re
import subprocess

def is_valid_github_url(url):
    pattern = (
        r"https://github\.com/"
        r"[A-Za-z0-9-]+/"
        r"[A-Za-z0-9_.-]+/?"
    )

    return re.fullmatch(pattern, url) is not None


def clone_repository(url, destination):

    if not is_valid_github_url(url):
        raise ValueError("Invalid GitHub repository URL")

    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"

    subprocess.run(
        [
            "git",
            "-c", "protocol.file.allow=never",
            "clone",
            "--depth", "1",
            "--no-recurse-submodules",
            "--",
            url.rstrip("/"),
            str(destination)
        ],
        check=True,
        capture_output=True,
        text=True,
        timeout=60,
        env=env
    )
