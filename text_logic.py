def count_vowels(text):
    if not isinstance(text, str):
        raise TypeError("Ievadei jābūt tekstam")

    vowels = "aeiouāēīūo"
    return sum(1 for c in text.lower() if c in vowels)


def count_consonants(text):
    if not isinstance(text, str):
        raise TypeError("Ievadei jābūt tekstam")

    vowels = "aeiouāēīūo"
    return sum(1 for c in text.lower() if c.isalpha() and c not in vowels)


def is_palindrome(text):
    if not isinstance(text, str):
        raise TypeError("Ievadei jābūt tekstam")

    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]