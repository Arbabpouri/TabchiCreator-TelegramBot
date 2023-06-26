from re import sub, match

def is_phone(phone: str):
    phone = sub("\s+", "" ,phone.strip())
    if match(r"^\+989[0-9]{9}$", phone):
        return [True,phone]
    elif match(r"^989[0-9]{9}$", phone):
        return [True, f"+{phone}"]
    elif match(r"^09[0-9]{9}$", phone):
        return [True, f"+98{phone[1::]}"]
    elif match(r"^9[0-9]{9}$", phone):
        return [True, f"+98{phone}"]
    
    else:
        return [False]