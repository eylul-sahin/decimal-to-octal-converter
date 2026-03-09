# Decimal to Octal Converter

def decimal_to_octal(decimal_number):
    return oct(decimal_number).replace("0o", "")

decimal_number = int(input("Enter a decimal number: "))
octal_number = decimal_to_octal(decimal_number)

print("Octal equivalent:", octal_number)