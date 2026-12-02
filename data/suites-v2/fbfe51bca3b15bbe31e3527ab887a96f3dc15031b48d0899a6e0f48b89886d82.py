import pytest
from solution import encoder

CASES = [(['ABAABABAABABAA'], '0A0B1A2A4A4B3'), (['AAAAAAAAAAAAAAA'], '0A1A2A3A4A'), (['ABCDDEFGABCDEDBBDEAAEDAEDCDABC'], '0A0B0C0D4E0F0G1B3D0E4B2D10A1E4A10D9A2C')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_encoder(args, expected):
    assert encoder(*args) == expected
