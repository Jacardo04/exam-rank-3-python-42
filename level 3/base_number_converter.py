def number_base_converter(number: str, from_base: int, to_base: int) -> str:

    # Create all possible digits for bases 2-36
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Check if either base is invalid
    if (from_base < 2 or from_base > 36) or (to_base < 2 or to_base > 36):
        return "ERROR"

    # Convert input to uppercase so a-z and A-Z are treated the same
    number = number.upper()

    # Store the decimal value here
    decimal = 0

    # Create a for loop for char in number
    for char in number:

        # If the character is not a valid digit, return an error
        if char not in digits:
            return "ERROR"

        # Convert the character into its numeric value using index
        digit_index = digits.index(char)

        # Check if the digit is allowed in the source base
        if digit_index >= from_base:
            return "ERROR"

        # Build the decimal number one digit at a time
        decimal = decimal * from_base + digit_index

    # Special case: zero stays zero in every base
    if decimal == 0:
        return "0"

    # Store the converted result here
    result = ""

    # Keep converting until no value remains
    while decimal > 0:

        # Get the remainder for the target base
        remainder = decimal % to_base

        # Convert the remainder back into a digit and add it to the front
        result = digits[remainder] + result

        # Remove the digit we just processed
        decimal = decimal // to_base

    # Return the converted number
    return result
