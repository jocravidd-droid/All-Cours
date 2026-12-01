from convertisseur import convert_dec_bin, convert_bin_dec


def test_convert_dec_bin():

    x = convert_dec_bin(50)
    assert x == [1, 1, 0, 0, 1, 0]


def test_convert_bin_dec():

    y = convert_bin_dec(110010)
    assert y == 50
