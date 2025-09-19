def is_palindrome(text):
    text = input("Type your text: ")
    if(text == text[::-1]):
        return True
    else:
        return False


def is_isogram(text):
    letters = []
    for letter in text:
        if letter.isalpha():
            if letter in letters:
                return False
            letters.append(letter)
    return True


def is_pangram(text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for char in alphabet:
        if char not in text.lower():
            return False
    return True



def is_anagram(text1, text2):
    n1 = len(text1)
    n2 = len(text2)
    if n1 != n2:
        return False
    text1 = sorted(text1)
    text2 = sorted(text2)
    for i in range(0, n1):
        if text1[i] != text2[i]:
            return False
    return True


def is_blanagram(text1, text2): #optional
    """ #tai cate o litera din fiecare din fiecare cuvant si verific daca sunt anagrame
    >>> is_blanagram('Justin Timberlake', "I'm a berk but listen")
    True
    """
    pass

