import os
from src.archiver import extract_archive

def test_extract_with_paths(sample_archive, temp_dir, expected_files):
    extract_archive(sample_archive, temp_dir)
    for file in expected_files:
        assert os.path.exists(os.path.join(temp_dir, file)), f"Файл {file} не извлечён"