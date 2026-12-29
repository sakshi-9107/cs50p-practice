
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Rule 1: Minimum 2 and maximum 6 characters
    if len(s) < 2 or len(s) > 6:
        return False

    # Rule 2: First two characters must be letters
    if not s[0].isalpha() or not s[1].isalpha():
        return False

    # Rule 3: Only letters and numbers allowed
    if not s.isalnum():
        return False

    # Rule 4: Numbers must be at the end
    number_started = False

    for char in s:
        if char.isdigit():
            if not number_started:
                if char == "0":
                    return False
                number_started = True
        elif number_started:
            return False

    return True


main()
