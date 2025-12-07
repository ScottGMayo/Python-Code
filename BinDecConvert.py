import os


def binary_to_decimal(binary_number):

    decimal = 0

    for i in range(len(binary_number), 0, -1):
        decimal = decimal + (2**(i-1))*int(binary_number[len(binary_number)-i])

    return decimal


def decimal_to_binary(decimal_number):

    binary = "0"
    decimal_number = int(decimal_number)

    if decimal_number > 0:
        binary = ""

        while decimal_number > 0:
            decimal_number, remainder = divmod(decimal_number, 2)
            binary = str(remainder) + binary

    return binary


def dotted_notation(dot_notation):
    ### Dotted notation ###
    octet = dot_notation.split('.')
    dot_notation = ""

    for n in range(0, 4):
        if selection == 3:
            converted_octet = binary_to_decimal(octet[n])
        else:
            converted_octet = decimal_to_binary(octet[n])

        dot_notation = dot_notation + str(converted_octet)

        if n < 3:
            dot_notation = dot_notation + "."

    return dot_notation


def menu(menu_selection):

    for key, value in options.items():
        print(f"{key}: {value}")

    while menu_selection < 1 or menu_selection > 4:

        try:
            menu_selection = int(input("Enter choice: "))
        except:
            menu_selection = 0

    return menu_selection


### MAIN PROGRAM ###
options = {
    1: "Enter Binary Number: ",
    2: "Enter Decimal Number: ",
    3: "Enter Dotted Notation in Binary: ",
    4: "Enter Dotted Notation in Decimal: "
}

procalls = {
    1: binary_to_decimal,
    2: decimal_to_binary,
    3: dotted_notation,
    4: dotted_notation
}

os.system('cls')  # Windows clear screen
selection = menu(0)
converted_number = procalls[selection](input(options[selection]))
print(f"Conversion: {converted_number}")
