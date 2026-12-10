from kRCC import Rotating_CC_Encryption, Rotating_CC_Decryption

def tests():
    rcc = Rotating_CC_Encryption()
    rccD = Rotating_CC_Decryption()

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

    #Decryption
    #Test 8 - Case Retention
    encrypted_CS = rcc.RCC_encrypt("Hello", (3, 5))
    obs_CS = rccD.get_observations("Hello", encrypted_CS, 0)
    assert rccD.find_key(obs_CS) == "Test 8 - Decryption (Case Retention) - failed"

    # Test 9: Upper Case Retention
    encrypted_upper = rcc.RCC_encrypt("HELLO", (3, 5))
    obs_upper = rccD.get_observations("HELLO", encrypted_upper, 0)
    assert rccD.find_key(obs_upper) == "Test 9 - Decryption (Upper Case) - failed"

    # Test 10: Mixed Case Sentence Retention
    encrypted_sentence1 = rccD.RCC_encrypt("Hello World", (3, 5))
    obs_s1 = rccD.get_observations("Hello World", encrypted_sentence1, 0)
    assert rccD.find_key(obs_s1) == "Test 10 - Decryption (Mixed sentence casing) - failed"

    # Test 11: Commas and Inner Punctuation
    encrypted_sentence2 = rccD.RCC_encrypt("Hello, World!", (3, 5))
    obs_s2 = rccD.get_observations("Hello, World!", encrypted_sentence2, 0)
    assert rccD.find_key(obs_s2) == "Test 11 - Decryption (Commas and Inner Punctuation) - failed"

    # Test 12: Numbers
    encrypted_sentence3 = rccD.RCC_encrypt("Top 3 Artists", (3, 5))
    obs_s3 = rccD.get_observations("Top 3 Artists", encrypted_sentence3, 0)
    assert rccD.find_key(obs_s3) == "Test 12 - Decryption (Numbers) - failed"

    print("All tests passed!")

if __name__ == "__main__":
    tests()