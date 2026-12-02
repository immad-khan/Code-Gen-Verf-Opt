import pytest
from solution import reverse_and_combine_text

CASES = [(['dfghrtcbafed'], 'dfghrtcbafed'), (['234hh54 53455 sdfqwzrt rtteetrt hjhjh lllll12  44'], 'trzwqfdstrteettr45hh4325543544hjhjh21lllll'), (['sdfsdf wee sdffg 342234 ftt'], 'gffds432243fdsfdseewttf')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_reverse_and_combine_text(args, expected):
    assert reverse_and_combine_text(*args) == expected
