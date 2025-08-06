from src.archiver import list_archive

def test_list_archive_contents(sample_archive, expected_files):
    output = list_archive(sample_archive)
    for file in expected_files:
        assert file in output, f"Файл {file} не найден в архиве"

def test_list_archive_with_type(sample_archive, expected_files):
    output = list_archive(sample_archive)
    for file in expected_files:
        assert file in output, f"Файл {file} не найден в архиве"
    assert f"-t{ARCHIVE_TYPE}" in " ".join(output.command), "Тип архива не применён"