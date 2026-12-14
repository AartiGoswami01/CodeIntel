from repository import is_valid_github_url

def test_valid_url():
    assert is_valid_github_url(
        "https://github.com/user/project"
    )


def test_invalid_domain():
    assert not is_valid_github_url(
        "https://google.com/user/project"
    )


def test_local_path():
    assert not is_valid_github_url(
        "C:/Users/Lenovo"
    )


def test_invalid_protocol():
    assert not is_valid_github_url(
        "http://github.com/user/project"
    )


def test_command_injection():
    assert not is_valid_github_url(
        "https://github.com/user/project;dir"
    )
