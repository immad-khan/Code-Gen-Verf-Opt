
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_Inv_Count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?TYi|}s6kb~@?b|{Nl#2#0fGxZ&1$v_pte{9iB5L9n10k9yAx$75`@!%03Vs|PPz%cZ3;R5io!v9Ho!NK4Jl)IeGv}N+b1w7t_4A@AhU2e4*#GlrVjmQ))I8urzySbWl(^lghK}RO7~YLlSA?A=mwr51eOw+eAB{JM4)BC91;BW9(2VDoWE&VZa;!KUe*hi=egf<Oz67iRE&x8o=M;VhFlTe@zTbbj`yb$6z&pTOz#iZqz~6ws0B^=^4r%~u^|<0MXK{NHa1HPSfX{vh9I{2w8beTZ1XqV~Mfd`+1o#9n4cNkvb4?BqsxyEGfSZ6vfYZj3)SVK2SJ_lu0UQJThG!RS$`bZ2F99wCFuq*%P~JDov<}z+Y&w)ss9ek7)q_2}YQ4!j+Z!)msH=|9LEgz6p)Yr}ucjQd**9bdI(WVv%H<~cjQR4A8AaQ0*66n7t=e|9@5aWhsl&mo{=JJ1u-TdSSkwVlo4nITNvg{zwP5V92smFYaXADmRg2<o{?TO{+Ok<;u|(8KiH+-yY`%3)Tw)!kzUrcGaN{uLZ8%F@OF5R~l9SRUzj4f{dNAY2K6uoqbU&iFPv<&4#TRO=u!2QL|KU~nna$QB<;kdQt}QJy9yVso3g{OzZAmkp@rb%-L?!PH+lgA1ol<TY$~ugHRCG;~aVKKoAkxEJ4tYZEA%XCMcp|pQw>;!)W(HBd^=OurYW@+NVkY1e<&TBECHUonA<D`i3yzedEZ(O1!p-veq1r@g{o=0UXZ84g3Y`azKX{f*uZJfO=vh5^OJ|yU5r42UO*}JNnda-xD;RWQKKsQncRR0+@a%zpjm|(_?>Ii<n;}c+^Nuk_4nwQekpB7%@-9}Nsq0PhDd`yrRkhGLKmI<AYR?xZif|T=mqu(z3n}l5CL2ewJ4IhxH_bYVA@G-<1K89e^p$5T<4K9~m!ekE^_uw*TTWddLv<YlPZ{#8dX+CkqsOQdtSk3CMHN6T`o+pmrzVpskw)t6m>4X|X8^ggSrgh3gX2WNtM_8JY3v!?5;54dq*lZ{OS|2x&3W~>NU07J++Vb#!OfIF#Brj5Obx-&o>aee)isA@E!ED@P%c+%*;~TYO<Evf##_mpEYET3=PnBs^dAxRM((Ehg(#?}r3q3GiFhSSgISMkR;RWd^-#;5L^7WXk>4I+h7-;V3E}WvPMi`3$}e<$^)&~JRx4=uS!tV8vxq{c_TP?Yp5jLU8hPZbecF&;s$8I#zO!yQc`G8t5%ai57biS)rs><y!Kc3UuWG85ECY#TlzKc|x6QteS>*KKk>=a>vpCVzPMO)`DX8wXXB^d14Yh6blgF2y7Ajb-1dEhEt6TlTJ<gfP5jEaN@itJvSu+em)5JSKaZ1q9>90o>A>S)!n*JKX#*mk`>!$WfdR5O>FVxYZLns@xJD}4V>QfM2C7k(M$GzK*lv&5Ud}~$Tgk8tuda3I5@3X?=eDN<U3!f_T;$Qs4o8!bWa*scf^6d+UJoQJ?#r7G}!kd*0qG#&T7@pN)%uj80lqi?#LJw@}Nx-yu4XM~*zN9hC@h*bsq_|VL13M<gb(>8KPpw#x9k0~TfysC|f0fYxkWv3vhEO-Z@W0#Yu+g157P6&p?LRK;*vxY1`@pid{5tbL?sKCe')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_Inv_Count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
