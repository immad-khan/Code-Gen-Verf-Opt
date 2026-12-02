
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import fizz_buzz as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UFw@w2=6h#-4Of)%zO~ynAvT-&!$AZ|<Y`Y}|bbJL8l!&jOq#%ci0*Q(dKfx>#XgsIzvvhRto%d#D=l#qu3~%OphWrx&yU3q0^+%TM;!w%5T{2a2D2tV+k{i3^D8#&QNph`{l1^Dp9IECt!!WnqN{(Huw6*d<DnOb*ra-1aW<X{^=0N5_+#r)6c_52Av9j%=?x9$K%L!KwG?gGJkSdTykZKSQR_9y=Ak84<AX~UmxzH4XWT77?avGp1M$QDtCUUZ&S%D@DO$a0c5(U{nav3!BAggf2ps52{hieU_2(AQ34M+<}4@fr%PbUtN#F;vv*~b*M&;&tBK?Xs*AYC9OAmbn|otUjhPQ$#sQpkX;R+Xw5^U3n9zM_xvQxONM#)X$Q_9<UlSGz)dNG^tJ6l?Jf??=u!Tp^GNkP(n5dX9j!V8_DHl%nT8^c;t42>m?BeYVb3*D&WoP8&Kbvimt!Tw)h@bsJ<yCuT@rOYA`tL5Cjn6NSbNO#*Wj>Qk68<TN3t9b^!$GMra4Tpc<Qz4)5KNN$9y53VF84I;;{-yh*ePA~3QC#L8EN$IQqUbyr#{gUg50hK)AW<G<wg4~0==tK<R)f&d6Z^-dtt~(@;AlZlHZsgqRIo1bU0qlJ6pZoyxN9Gd')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_fizz_buzz(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
