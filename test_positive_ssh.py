import paramiko
import pytest

@pytest.fixture
def ssh_client():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        hostname="kilber_host",
        username="test_user",
        password="password"
    )
    yield client
    client.close()
    
#Positive tests
def test_list_archive_via_ssh(ssh_client, sample_archive):
    stdin, stdout, stderr = ssh_client.exec_command(f"unzip -l {sample_archive}")
    output = stdout.read().decode()
    assert "test_file1.txt" in output, "Файл не найден в архиве"

def test_extract_via_ssh(ssh_client, sample_archive, temp_dir):
    ssh_client.exec_command(f"unzip {sample_archive} -d {temp_dir}")
    stdin, stdout, stderr = ssh_client.exec_command(f"ls {temp_dir}")
    assert "test_file1.txt" in stdout.read().decode(), "Файл не извлечён"