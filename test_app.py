from app import get_message


def test_get_message():
    assert get_message() == "Hello! My Third  automated AWS CI/CD pipeline is working."
