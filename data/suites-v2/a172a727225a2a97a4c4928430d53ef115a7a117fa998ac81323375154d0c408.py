
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import parabola_directrix as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@sJ!=$U5I*nLz4f?86psA~v9naUPPDMO);bUvg3Yx;z{(<x);9JwqLslyb7Hjc2PB6eNgytW2)P*UV|UFv%RBSV%xg1u?8AIK&wT7oq19@wb*7z*pW?DJ_^*9o;C5Zt_dIsRnar8QVL$#dHg-?Oh@}qO3jJCR>kC7E_@wKd(GVsLYzHwLmxQqO5bKCkFblCv#uR>i5fhEXvN(s1tYy#C*(L1gTw%o}?+m-4-@su+QuINU2ye9?7X$}!Kh)*5sdM1}!55=TP7#uj`#?N~-=QD6q+U4ahunLT!!^Sp_y6FQ=`H8`Y&bCY-Aem0zdvz5)a65^v6O20c&6*5aVS=`=10Q@n<i$@8`xMzdxRX`814hAr7#>)$~QTS_Am7&()Wg+nHL%;I5m4j&4)u%C#8a$D;<;PdQs{+<v>YHE_Q@F=KC7&5pGmzIFNyv=@DbcrQ+wrug61&oy2bs_I43sLrEkLIS}JU>#5lXx;^mT#AG94@{S>g>+zlb&rMF_7_CCnznw59yWlK+H?zchdk~)&^jlkLEGJ!Fm3qf$px~L&jD{P^O4r#V?At=?A}_b>dqsVpn0&lPbE8Y<dju~^J!eD`_A1?5Qm?oX*3u^K*xQ#TUqbmF7_Dg#;b(}A1c%~km~SYTN$8RaKX_;E5)C4(FLf=9-LG_SX$j%iJo-*W%}&lWcfJKrX3>1e{caWQUvrn@-vzlhvQE0K@NgORv-gZ2qh|Z@JKu0Owa8(UGr{lFJ7)iQH|Oz~bVwvW?$P#2Yds{*cFaETjy*E(#)LF`Zn)FL!Bc~cNEh*q(iVct?~twt43kRx@$BxKJ>qxj<8YQT(M0*4&V_KWFf%{$#TK8O-#>xZn)?')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_parabola_directrix(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
