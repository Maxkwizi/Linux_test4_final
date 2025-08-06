#Negative tests

def test_broken_archive_via_ssh(ssh_client):
    stdin, stdout, stderr = ssh_client.exec_command("unzip /invalid/path.zip")
    assert "cannot find" in stderr.read().decode(), "Ожидалась ошибка"

def test_wrong_hash_via_ssh(ssh_client, sample_archive):
    stdin, stdout, stderr = ssh_client.exec_command(f"crc32 {sample_archive}")
    fake_hash = "00000000"
    assert stdout.read().decode().strip() != fake_hash, "Хеш неверный"