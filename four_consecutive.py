def has_four_consecutive_ones(s: str) -> bool:
    # Validate input
    if len(s) != 7:
        return False
    if not all(c in '01' for c in s):
        return False

    # Double the string to handle rotation
    doubled = s + s

    # Check if '1111' exists in doubled string
    return '1111' in doubled


# Tests
print(has_four_consecutive_ones("1010111"))  # True 
print(has_four_consecutive_ones("0001111"))  # True 
print(has_four_consecutive_ones("1010101"))  # False 
print(has_four_consecutive_ones("1110111"))  # True  
print(has_four_consecutive_ones("0000000"))  # False 







