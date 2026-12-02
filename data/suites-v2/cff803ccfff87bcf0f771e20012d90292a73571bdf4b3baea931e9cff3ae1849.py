
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_bidirectional as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#rOLE&V3{_(J@77l0q-hsjcE+b@R=GqE&{a3OZZ_R@bc>pzCBG0LMS-B~jW8Sv0`YnH(C>eWqBzao@6L~33q#*G^Yf#*&}O~4Z|Qn=e$<w3)`l+0dOh#fe;4g<_4@Xad%LlH<xHE6&5UwcL~<_%xwo%y+?n-Z*^y(rdu3_!XfE<@fg?&|9?cSDFM949%H42mSvg#GhRf=Dj>f**n61su(w_|d+0uJMA1qxN`oYqVhCZ^=;8{yYGo563))J&dn}H_({_MH0JeoxATj0LpHQ8y{9J#h<Z6EEz<*SF+kcQR2+IiOA(&o`FT%<W(r72jw&%=5b=o&eCy!OMXU9Y7wuIZbucXoO~T^I+fD@z*(tRF3H9I$?}^s}MASo+1#Us(w@5fV%;O>E>!rRgQWcd0a6kG-exat1$NM&T#ti8J_WzsKv9B5hkdY?a<=JJt^%(uC(jiTibWzKoc;=rl}oUT$w%jPoYIPv%Q8_LkU~dYM+N3*wuRAjTq?QG!zLoOdr0?1FhTMh9ZV4QHbzJ)gKz!96s-Z;Y%i_Q{a7gmo5Wy&6vO?Yz;YpFM9<S>SrOGL&S`sJcZpqeS>H;5qhdOdR*|O5-wjHFylzj7q~q%XGOY2Ojn7)Ml8aB~=c-OV5Yj-{m{&pszCd=i5~WC6!FxQ>7qZVjkU2ukDbApOY)SM7+&d<*>Pki8LyW&pK0B<bhZuhkv*_fL>%7Z~H`KWh%WG+uwtAGF7{b<|n9%6gt~s<hfN{-M>rgYURmJ3<ivw>`XRi3Zv7KN+#|<PP9tQ=PR?3z7nWk2j)*z$O=01rx8{dj8fzik3vU!ZbcLt$a|Baa#%O$p%qx+Mjm?Lrv#F_g;Q`k!c?%8$08{x)bCgG4;4)G?bod<^{f8eGXQs*c%u21_LC_d8kiGI)KAWVC;AFI5uiE{T0}hGW&C4DrZSi>BD?pPdCn7SC*_H5&xihBV4u$mMq#zXANQj?ZUy#Z^1JPEwa{3M6IZQjw`CIif)165kid-|bJw4Ua2fB0BJo0~ca%VIBPIOTL_m|mUP~oQBOkRcFh;T}O)?j6Im8$Fa5Q$5;5BmWVEU*`9gXj-OlLNM1e&?lc{lK%y&Febzz^==+&qFS%sp^VVD52)yAYoh-2C^QOlY;{K!NIVL*-h4wbkzj!coMWTczTP`VXq&bZubHo9M&B&R2}=qiyDkqC}gmVYh3895G7oYnZd*yiPHnxbra|0;o+Q#9a#`O~fQ(0TM8|u;l2`_h%^`np-8)`?In0VHP{Wwq$1ES<%_s|7DdR+;u8cQ|x;9AKr|wD*9*YeGbz9dhPuOMG@{b')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_bidirectional(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
