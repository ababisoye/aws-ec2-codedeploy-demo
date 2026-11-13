from app import get_message


def test_get_message():
    assert get_message() == "Hello! My AWS CodeDeploy application is running successfully."
