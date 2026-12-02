
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import centered_hexagonal_number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`huTS${(7zgm_G*hcNQ`6Mu%tL|a!<<{@d7hePQ<ttab)LS;ba~cP61oVlyod<tqKFD2x`>eILL#ChM52obi3o`pAtGHx2<<OC_`mr!e$W4T-uL~!Z*09!rBa<#ulxBvydl1eqVavTi1_0Yq#_B%<tvF&Ql?Q|QTx7?Dsxlb5b-9jAE!zs^=7p2`d&&Y6R!%`W-k_h@Ax>m=iUYs3#w`IX-V4ZBPgj9iT^BdPSAw2C~9kILb)VAYoAP0vJu7YIy!wl#BCut2l-;9X{Th`bnc^Znr21ub_Mk|L0&eJ*dT8kXqs83#ineH(X?h1pV=sBlH_u<k&|aoTrHzyp(K^i8>5tL0X=P|{nYJ-N~yO(db@S58S1S?v7wlH&qH3dk~kriT_hJFLp>xHAn~2FqES|inOPa3740ZKw^On}l52zEoOGc0&qc|6Nm^ST4pFid#T5r7b0xW9He91*8;akZwDS&#zMmuy5~(9;hy1uik`J*akhma^`)Cga*~7fsF-&iGrT9)-)GT?9_)^BKhxXiwV($P=&X(kY{=*<8b5Y!gr(~8SJrP<?8c>|q)BbZHOL5ejA-(0353bTa^TZ=-Hu>Jxpm?{4CZtO;zyEhXC9_dnh^5utkQW}36v$K<NfyL&lq4B)PeT#`83`bXglw`TLEarAsfKvXB*!6t4w4i=))MJ-nQ}UNP}=~Vt_#J$Vd}L&7L6oTkYW=}v&ghX(<;3cUOkE(2dMWjM9nACL4JjhBtY(ml0-o+2a+7y{h@Hz5y%#2x*^U{l5of!HAysNVjoE&B$e-;5fYO`k_oZLkn})akCSM3Uv^$A9&$67q!6MclT<=>3?!)#mzJa#qMIT)0jUWmF+rA7=ozKSGfHpI<M&yE;+Q}6;{RE>HBAx*`NWwx$hZ9@3gquBNh~gAWc~xd2&NS')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_centered_hexagonal_number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
