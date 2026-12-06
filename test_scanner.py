from scanner import is_supported, read_file, scan_repository


def test_python_file():
    assert is_supported("main.py") == True


def test_unsupported_file():
    assert is_supported("image.jpg") == False


def test_sensitive_file():
    assert is_supported("secrets.txt") == False


def test_uppercase_extension():
    assert is_supported("HELLO.PY") == True


def test_missing_file(tmp_path):
    assert read_file(tmp_path / "missing.py") is None


def test_read_file(tmp_path):
    file = tmp_path / "sample.py"
    file.write_text("print('Hello')", encoding="utf-8")

    assert read_file(file) == "print('Hello')"


def test_large_file(tmp_path):
    file = tmp_path / "large.py"
    file.write_text("a" * (1024 * 1024 + 1))

    assert read_file(file) is None


def test_ignored_directory(tmp_path):
    folder = tmp_path / "node_modules"
    folder.mkdir()

    file = folder / "demo.js"
    file.write_text("console.log('Hello')")

    assert scan_repository(tmp_path) == []
