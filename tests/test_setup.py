from auth_service.security import (
    hash_password,
    verify_password
)


def test_basic_addition():
    assert 2 + 3 == 5


def test_password_hashing():

    password = "TestPassword123"

    hashed = hash_password(password)

    assert hashed != password


def test_correct_password():

    password = "TestPassword123"
    hashed = hash_password(password)

    assert verify_password(password, hashed)


def test_wrong_password():

    hashed = hash_password("CorrectPassword")

    assert not verify_password(
        "WrongPassword", hashed
    )


def test_password_random_salt():

    password = "SamePassword123"

    hash1 = hash_password(password)
    hash2 = hash_password(password)

    assert hash1 != hash2
