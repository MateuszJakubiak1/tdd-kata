import pytest
from password import validate_password, is_valid_password

@pytest.mark.parametrize("password, expected",[
        ("Abc1!", "too short"),
        ("Abcdefg!", "no digit"),
        ("abcdefg1!", "no uppercase letter"),
        ("Abcdefg12", "no special character")
    ])

def test_password_validation_rules(password, expected):
    assert expected in validate_password(password)

@pytest.mark.parametrize("password, expected", [
    ("Abcdefg1!", True),
    ("Abc1!", False),
])
def test_is_valid_password(password, expected):
    assert is_valid_password(password) is expected