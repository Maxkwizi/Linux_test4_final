from src.crc32 import calculate_crc32


def test_crc32_hash(sample_archive):
    our_hash = calculate_crc32(sample_archive)

    import subprocess
    sys_hash = subprocess.run(["crc32", sample_archive], capture_output=True, text=True).stdout.strip()

    assert our_hash == sys_hash, f"Ожидался {sys_hash}, получен {our_hash}"