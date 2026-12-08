def valid(n):
    if not isinstance(n, str):
        return False, "Not a string"

    if " " in n:
        return False, "Contains spaces"

    if not 3 <= len(n) <= 15:
        return False, "Invalid length"

    return True, "Valid username"


usernames = [
    "Daksh",
    "ab",
    None,
    123,
    "hello world",
    "abcdefghijklmnop",
    "Riya123"
]

for n in usernames:
    print(n, valid(n))