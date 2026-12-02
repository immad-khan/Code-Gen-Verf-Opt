
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import car_race_collision as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${67JxE(o6vuCTNt&oJFKPX@DZ#X+X>D3jTg@UR2weoR;0G>kqwqkGye)g_)FHar$%0EphYpTH1`!d3F5(nO)oUlM3f;{ANZ$M7avuENIsfx<&%MV}N~!0@v8VRY4KUuC8LtxqCP>5<VzN&FW{gQAOpb{Urjv;uCc&f`rpP1=Q(^L`W~`!zh!hp$3M25zH;~T*m^bXx0w1%_CDxS($_IuU)d4)lItw626s4h~%Ut0X_<VSFZ(??UvtvGX6BEqG_OnhqbRwMnA&AAjr$K%Oh`a_-K_ag}vh33ZvO&t$KlEPOqu#rvQ_lVw<m*!+Ju*XsNK|rhh5aCyzmw|{xyn0~D+E*G-WR39BoPct7uZKmIZnB(YbY0flX6xnj8ar9$QD-^lfI}6Sqn>5u6+*iN5g6f$C#M8$b2^(er8}p-iO`TbCBw!OY|q;?F8wEp<h`geP3O_bMP1G>o)wXa<z|TySUm2)Z*zIM@?2uD~@_1HE>i5qRLsf20aUW5u>P=a@Y9mLWnBeT)CD1MZa6K)bEs>co*rs02v`2{ZW*=NqPO7=WYTj*PaZzT<!kIEa62`YG-19&bRDnWbk_}M5?182_n`hs>_ek`FQJ-Hq8Q`<Ow`C2B?n_;LT=I`vae&6sc7~%wCFmCvOHt$)(nlyt!}TbJ#>=Ue+#7WB{bh_c$d9{X~XAa-?J9Cdt$0_zc14e<P7;n3dWdjo$)S%qK1')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_car_race_collision(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
