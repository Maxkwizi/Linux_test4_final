import pytest
import tempfile
from pathlib import Path
import time
import os
import subprocess

@pytest.fixture
def sample_archive():
    return "test_data/sample.zip"

@pytest.fixture
def expected_files():
    return ["file1.txt", "folder/file2.txt"]

@pytest.fixture
def temp_dir():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir

@pytest.fixture(autouse=True)
def log_test_stats(request):
    yield
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    config = request.config
    file_count = config.getoption("--file-count", default=0)
    file_size = config.getoption("--file-size", default=0)

    with open("/proc/loadavg", "r") as f:
                cpu_stats = f.read().strip()

    with open("../stat.txt", "a") as log_file:
        log_file.write(
        f"{timestamp}, {file_count}, {file_size}, {cpu_stats}\n"
        )

def pytest_addoption(parser):
    parser.addoption("--archive-type", action="store", default="zip", help="Тип архива (zip, 7z, tar)")

@pytest.fixture
def archive_type(request):
    return request.config.getoption("--archive-type")