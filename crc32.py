import subprocess

def calculate_crc32(file_path: str) -> str:
    result = subprocess.run(["crc32", file_path], capture_output=True, text=True)
    return result.stdout.strip()