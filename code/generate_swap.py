import json

numbers = ["0", "1", "2"]
special_characters = ["'", "+", "-", "*", "/", "=", "(", ")"]
end_sig = "P"


def replace_str(string: str) -> str:
    output = ""
    for character in string:
        if character == "ε":
            output += end_sig
        elif character == "S":
            output += "ε"
        elif character.isupper():
            output += character.lower()
        elif character.islower():
            output += character.upper()
        else:
            output += character
    return output


def replace_all(inp):
    if isinstance(inp, str):
        return replace_str(inp)
    elif isinstance(inp, dict):
        return {key: replace_all(value) for key, value in inp.items()}
    elif isinstance(inp, list):
        return [replace_all(x) for x in inp]



