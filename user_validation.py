import re
from datetime import date

class UserValidation:
    # ---------------- Email ----------------
    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        email = email.strip()
        # word chars/dot/hyphen before @, one or more subdomains, TLD >= 2 letters
        pattern = r'^[\w\.-]+@([\w-]+\.)+[A-Za-z]{2,}$'
        return re.fullmatch(pattern, email) is not None

    # ---------------- Username ----------------
    @staticmethod
    def validate_username(username: str) -> bool:
        if not username or not isinstance(username, str):
            return False
        pattern = r'^[A-Za-z0-9_]{3,20}$'
        return re.fullmatch(pattern, username) is not None

    # ---------------- Egyptian Phone Number ----------------
    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        # يقبل الصيغ التالية:
        # 010xxxxxxxx  /  011xxxxxxxx  /  012xxxxxxxx  /  015xxxxxxxx
        # أو  +2010xxxxxxxx / 2010xxxxxxxx
        pattern = r'^(?:01[0125]\d{8}|(?:\+?20)1[0125]\d{8})$'
        return re.fullmatch(pattern, phone) is not None

    # ---------------- Egyptian National ID ----------------
    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        """
        14 digits: C YY MM DD GG SSSS V
        C in {2,3}; YY year (century depends on C); valid calendar date; GG governorate 01..88 (not 00)
        We don't enforce checksum because it's not required in the assignment.
        """
        if not national_id or not isinstance(national_id, str):
            return False
        if not national_id.isdigit() or len(national_id) != 14:
            return False

        c = national_id[0]
        yy = int(national_id[1:3])
        mm = int(national_id[3:5])
        dd = int(national_id[5:7])
        gov = int(national_id[7:9])

        # Century check
        if c not in ("2", "3"):
            return False
        year = (1900 + yy) if c == "2" else (2000 + yy)

        # Governorate code 01..88 (simple bound as required)
        if gov < 1 or gov > 88:
            return False

        # Validate calendar date
        try:
            date(year, mm, dd)
        except ValueError:
            return False
        return True
