def phone_number_standardizer(phone_number):
    phone_number = phone_number.strip().replace(" ", "").replace("-", "")
    if phone_number.startswith("0") and len(phone_number) == 10:
        return "+245" + phone_number[1:]
    elif phone_number.startswith("+254") and len(phone_number) == 13:
        return phone_number
    elif phone_number.startswith("254") and len(phone_number) == 12:
        return "+" + phone_number
    else:
        raise ValueError("Invalid phone number format")
    
# test cases
print(phone_number_standardizer("254712861662"))  # Output: +245712861662
print(phone_number_standardizer("+254712861662"))  # Output: +254712861662
print(phone_number_standardizer("254712861662"))  # Output: +254712861662
print(phone_number_standardizer(" 0712-861-662 "))  # Output: +245712861662