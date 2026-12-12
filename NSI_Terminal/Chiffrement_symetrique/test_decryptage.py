from decryptage import decrypt


def test_decrypt():
    normal = decrypt("00000000000000000000000000000000", "king")
    assert (normal) == "king"
    avance = decrypt(
        "00000000000000000000000000000000",
        "01101011011010010110111001100111",
        binaire_key=True,
    )
    assert (avance) == "king"


if __name__ == "__main__":
    test_decrypt()
