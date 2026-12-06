from kRCC import Rotating_CC

def tests():
    rcc = Rotating_CC()

    # Test 1 - empty string
    assert rcc.RCC_encrypt("", (3, 5)) == "", "Test 1 - empty string - failed"

    # Test 2 - single letter
    assert rcc.RCC_encrypt("A", (3, 5)) == "D", "Test 2 - single letter - failed"

    # Test 3 - multiple letters
    assert rcc.RCC_encrypt("AA", (3, 5)) == "DF", "Test 3 - multiple letters - failed"

    # Test 4 - non-alphabetic character
    assert rcc.RCC_encrypt("A A", (3, 5)) == "D F", "Test 4 - non-alphabetic characters - failed"

    # Test 5 - Case sensitive
    assert rcc.RCC_encrypt("Aa", (3, 5)) == "Df", "Test 5 - case sensitive letters - failed"

    # Test 6 - Alphabet wrapping 
    assert rcc.RCC_encrypt("Z", (3, 5)) == "C", "Test 6 - alphabet wrapping - failed"

    # Test 7 - Uppercase alphabet wrapping
    assert rcc.RCC_encrypt("Zz", (3, 5)) == "Ce", "Test 7 - uppercase alphabet wrapping - failed"

    # Decryption
    # Test 8: Case Retention ("Hello" = "Jirty")
    encrypted_CS = rcc.RCC_encrypt("Hello", (3, 5))
    assert rcc.RCC_decrypt(encrypted_CS, (3, 5)) == "Hello", "Test 8 - Decryption (Case Retention) - failed"

    # Test 9: Upper Case Retention ("HELLO" = "JIRTY")
    encrypted_upper = rcc.RCC_encrypt("HELLO", (3, 5))
    assert rcc.RCC_decrypt(encrypted_upper, (3, 5)) == "HELLO", "Test 9 - Decryption (Upper Case) - failed"

    # Test 10: Mixed Case Sentence Retention ("Hello World" = "Jirty Ygtnf")
    encrypted_sentence1 = rcc.RCC_encrypt("Hello World", (3, 5))
    assert rcc.RCC_decrypt(encrypted_sentence1, (3, 5)) == "Hello World", "Test 10 - Decryption (Mixed sentence casing) - failed"

    # Test 11: Commas and Inner Punctuation
    encrypted_sentence2 = rcc.RCC_encrypt("Hello, World!", (3, 5))
    assert rcc.RCC_decrypt(encrypted_sentence2, (3, 5)) == "Hello, World!", "Test 11 - Decryption (Commas and Inner Punctuation) - failed"

    # Test 12: Numbers
    encrypted_sentence3 = rcc.RCC_encrypt("Top 3 Artists", (3, 5))
    assert rcc.RCC_decrypt(encrypted_sentence3, (3, 5)) == "Top 3 Artists", "Test 12 - Decryption (Numbers) - failed"

    # Test 13 - Empty shift sequence
    assert rcc.RCC_encrypt("", ()) == "", "Test 13 - Empty shifts - failed"

    print("All tests passed!")

if __name__ == "__main__":
    tests()