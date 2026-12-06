from password import validate_password

def test_valid_password_returns_empty_list():
    assert validate_password("Abcdef1!") == []

def test_password_too_short():
    assert validate_password("Abc1!") == ["too short"]

def test_password_without_digit():
    assert validate_password("Abcdefg!") == ["no digit"]

def test_password_without_uppercase_letter():
    assert validate_password("abcdefg1!") == ["no uppercase letter"]


