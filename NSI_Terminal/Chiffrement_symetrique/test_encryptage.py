from encryptage import verification_longeur, transfo, methode_xor, encrypt, caracteres


def test_verification_longeur():
    verif = verification_longeur("king", "mokila")

    assert verif == "kingki"
    verif_avance = verification_longeur("000000", "motsaleatoire")

    assert verif_avance == "0000000000000"


def test_transfo():
    tr = transfo("king", "jkila", caracteres)

    assert tr == (
        "0110101001101011011010010110110001100001",
        "01101011011010010110111001100111",
    )


def test_methode_xor():

    assert methode_xor("0101", "0110") == "0011"

    assert methode_xor("11110000", "10101010") == "01011010"


def test_encrypt():

    res_normal = encrypt("40", " 4")
    assert res_normal == ("0001010000000100", "0010000000110100")

    res_cle_courte = encrypt("40", " ")
    assert res_cle_courte == ("0001010000010000", "0010000000100000")

    res_erreur_type = encrypt(1234, "cle")
    assert res_erreur_type == ("[ERROR] : La clée en chaine de caractére !", "")


if __name__ == "__main__":
    test_verification_longeur()
    test_transfo()
    test_methode_xor()
    test_encrypt()
    print("Tous les tests sont passés avec succès !")
