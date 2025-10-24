import pytest
from user_validation import UserValidation as UV

# ---------------- Email ----------------
def test_valid_email_returns_true():
    assert UV.validate_email("user@example.com")

def test_missing_at_symbol_returns_false():
    assert not UV.validate_email("userexample.com")

def test_missing_domain_returns_false():
    assert not UV.validate_email("user@")

def test_invalid_tld_returns_false():
    assert not UV.validate_email("user@mail.c")

def test_email_with_subdomain_is_valid():
    assert UV.validate_email("user@mail.company.com")

def test_email_with_special_chars_is_valid():
    assert UV.validate_email("ramy.gomaa_21@mail.co")

def test_uppercase_email_is_valid():
    assert UV.validate_email("USER@MAIL.COM")

def test_email_with_space_returns_false():
    assert not UV.validate_email("user name@mail.com")

def test_empty_email_returns_false():
    assert not UV.validate_email("")

def test_none_email_returns_false():
    assert not UV.validate_email(None)


# ---------------- Username ----------------
def test_valid_username_returns_true():
    assert UV.validate_username("ramy_gomaa")

def test_username_too_short_returns_false():
    assert not UV.validate_username("ab")

def test_username_too_long_returns_false():
    assert not UV.validate_username("ramygomaaisaverylongusername")

def test_username_with_spaces_returns_false():
    assert not UV.validate_username("ramy gomaa")

def test_username_with_symbols_returns_false():
    assert not UV.validate_username("ramy@123")

def test_username_with_digits_is_valid():
    assert UV.validate_username("ramy123")

def test_empty_username_returns_false():
    assert not UV.validate_username("")

def test_none_username_returns_false():
    assert not UV.validate_username(None)


# ---------------- Phone Number ----------------
def test_valid_vodafone_number():
    assert UV.validate_phone_number("01012345678")

def test_valid_orange_number():
    assert UV.validate_phone_number("01234567890")

def test_valid_etisalat_number():
    assert UV.validate_phone_number("01198765432")

def test_valid_we_number():
    assert UV.validate_phone_number("01555555555")

def test_valid_vodafone_with_country_code():
    assert UV.validate_phone_number("201012345678")

def test_valid_orange_with_country_code():
    assert UV.validate_phone_number("201234567890")

def test_invalid_prefix_returns_false():
    assert not UV.validate_phone_number("01812345678")

def test_phone_too_short_returns_false():
    assert not UV.validate_phone_number("0101234567")

def test_phone_too_long_returns_false():
    assert not UV.validate_phone_number("010123456789")

def test_phone_contains_characters_returns_false():
    assert not UV.validate_phone_number("01012abc678")

def test_empty_phone_returns_false():
    assert not UV.validate_phone_number("")

def test_none_phone_returns_false():
    assert not UV.validate_phone_number(None)


# ---------------- National ID ----------------
def test_valid_national_id_returns_true():
    # Example: 29812251234567 -> 1998-12-25, governorate 12 valid
    assert UV.validate_national_id("29812251234567")

def test_national_id_too_short_returns_false():
    assert not UV.validate_national_id("2981225123456")

def test_national_id_too_long_returns_false():
    assert not UV.validate_national_id("298122512345678")

def test_national_id_contains_letters_returns_false():
    assert not UV.validate_national_id("2981225AB34567")

def test_invalid_century_code_returns_false():
    assert not UV.validate_national_id("19812251234567")

def test_invalid_month_returns_false():
    assert not UV.validate_national_id("29813251234567")

def test_invalid_day_returns_false():
    assert not UV.validate_national_id("29812323234567")

def test_invalid_governorate_returns_false():
    assert not UV.validate_national_id("29812380034567")

def test_empty_national_id_returns_false():
    assert not UV.validate_national_id("")

def test_none_national_id_returns_false():
    assert not UV.validate_national_id(None)
