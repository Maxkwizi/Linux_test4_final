import subprocess
from pathlib import Path
import configparser

config = configparser.ConfigParser()
config.read("config.ini")
ARCHIVE_TYPE = config["archive"]["type"]

def list_archive(archive_path: str) -> str:
    result = subprocess.run(["unzip", "-l", archive_path], capture_output=True, text=True)
    return result.stdout

def extract_archive(archive_path: str, output_dir: str) -> None:
    Path(output_dir).mkdir(exist_ok=True)
    subprocess.run(["unzip", archive_path, "-d", output_dir], check=True)

def list_archive(archive_path: str) -> str:
        result = subprocess.run(
            ["tar", "l", "-t", ARCHIVE_TYPE, archive_path],
            capture_output=True,
            text=True
        )
        return result.stdout