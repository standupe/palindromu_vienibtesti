import unittest
from text_logic import count_vowels, count_consonants, is_palindrome

# Pieraksti šeit komentārā, ar kādu komandu tev izdevās iegūt uzdevuma repozitoriju. (2 punkti)

# Palindroms ir vārds, skaitlis, frāze vai simbolu sakopojums, kas vienādi izlasāms no abām pusēm. 
# Palindroma piemēri ir vārds "Anna", skaitlis "11911", frāze "Sapals arī tad ēda tīras lapas".

# Par katru pareizi sastādītu testu pienākas 2 punkti.

class TestTextLogic(unittest.TestCase):

    # test_skaitit_patskanus_normals
    def test_count_vowels_normal(self):
        pass

    # test_skaitit_patskanus_tuksums
    def test_count_vowels_empty(self):
        pass

    # test_skaitit_patskanus_nederigs
    def test_count_vowels_invalid(self):
        pass

    # test_skaitit_lidzskanus_normals
    def test_count_consonants_normal(self):
        pass

    # test_skaitit_lidzskanus_simboli
    def test_count_consonants_symbols(self):
        pass

    # test_skaiti_lidzskanus_nederigs
    def test_count_consonants_invalid(self):
        pass

    # test_palindroms_patiess
    def test_palindrome_true(self):
        pass

    # test_palindroms_nepatiess
    def test_palindrome_false(self):
        pass

    # test_palindroms_ar_atstarpe,
    def test_palindrome_with_spaces(self):
        pass

    # test_palindroms_nederigs
    def test_palindrome_invalid(self):
        pass


if __name__ == "__main__":
    unittest.main()