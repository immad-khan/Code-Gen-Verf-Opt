
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import even_binomial_Coeff_Sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rk*K!j<5ZpT*;=lpfB;!<i0NXM-nHOwCa3C3j6FDb=Fje;j`cHqsRrw=)yQkak-5ouws-`FO%=F0K|D%*@)%K&}D^K*37SBp$sq3f7mbiE_$LDzQbW}{1Q^ulFSiToe_o(tdafN3!?bPF}$MmBjvJ9B430Y2-brM*9h;@<*-^wGdp&j!!TLw+Wlq`>Q#v_!hXR%D1vpUB=^u61_MoYFaEZQ+|aQu+*X^`co*imZnkuqz9h*vtI?zj_+6UM)d3Rzq&!1_G!yJ!OYCGu(5Y}0-$sbIy&pn!bX@M;o^T1C!UUWT0!v-^Jb2C&N-tJ!f_`)a_*Y9-$ct6}%~Z*dMyi*JR|DzfN3zb<Kb%uIr7tpzNx|K$KfmB#^Q_mn>gFmS)BvBUyUtT}x5`p=eZNnzVU=h*Wl#hXCQC7%!7$u*Y`&FYGa&=qWiETD&M-mvab9~~v_6H2-6Rw7m3a1m17O&1}po++nBmeZw$qAxm=!sfn-OtJNIWhPj%iR!UFlYJlPXeXQ(-NIAls|Ax8@8`mfr}`Ff)_-NXsn41B^-=1Iru;#|NeM4P{uDjYXM~R4OZiB1UnQJw@~_+xWw@oB?bC%UDsP%JhpwELI{hbmP`9_;%EbDU)D>y&nF^*z-0r%0Ndx+xpjD`9J<La)w45mHW;cwYoOe7H(A_(!JL13KMdD^YOObS)UnHD1`bJ=k-?lv^Zj9#sR*1)RFDRN5RXxvkV*6UihFg3dqNLgx&PmFdWjjr7&aq<``u~8AGll=fa}Z9U;C%=L%scb')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_even_binomial_Coeff_Sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
