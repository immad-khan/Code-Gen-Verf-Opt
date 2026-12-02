
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import number_of_substrings as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E7Nla5w6m4lKr7cq_f<{GzNH7ed5@H+}Dq5g1Wk?+elGjq?Eg+=}V~B}~iII&au80fgjmEfgh?;2JxCi4#*|^etH=4LKCcX}|=ha{MQ-3k(T|jf+z31Hf#{2$Tp$3DY$+Ti*|K?335ELxz*RfTNnQ0~k8>$MUs*q3yy3Yo|fF>3a6QK%~MI@o!%A-Xk!jU=%h;Ra%?AX$aE!L#E0o7%M7vTc7mhf$3n3ItRMzk#_=}-&UT$<KMvC)<88#DQUCRJi4MEJ(#IO_F<!{Okmhzr$D5x>W1P$`D|7A-c3vJ>GC8f_LgVnX|jU{{^V%7s=14BmwB+cUz)y_eB@-`d9F2(5*H;8lQ-8G6<Z&|PZLz7zr4K{ZI<Ex0a2GoFFDsfZoBy-7OQxC#8~*0*mj0Q=hYtbgM8?v)%>3gEXH0LJA5$l<E20IqFo+djp_den0hD{i1{Pw<8L4YWlbo*nzGRc0^;(D|@D=X9(fPW%0eAOg6=8>M<VaAMnLdp%^he`s)IUg%6a!Q!1=g4+6&d1iw1xDt*i$qc~mVK?oR;4p&h{qcC!#XzFz(rY%r-7VdjUd8_IltrBCZED87ZB}LiDusTk2J&vza652KhqZ`M7X8Z_px1%#hLbBYnMBOEr~*2~@XM)q5&{Z03G1bJaC?DUAuosc6(`R#4G?t~dcO-&C{8SLwgI=`tSC;@zpMcEqrN61Y%?CcZE}N}#<OioWr|WsuegBpx;~^*g+6M8;I^z`IDs8s6q<<_p4`FtO24=@7TV#4Jp5TAxm5}zy&3>MfNg>tXMfdW=7kBpxC|pjHL0)GlUM=trV4m{viy@}R7Q(=`p^OJhtxz%cVWqTNez?+Lf_RwG!xloTf(d2VwTwyNbF8SKQ`kXLCh}x@jxaxe@C!-R!;)%1J-j5vd~}X$!^HueXhgNL};5Aa=M)Ba9BX@IxHlHP6y8Q`O^vsk7i^?ak6$u@<~kS6viTcfv|=K#3uY$2C!t^D?j$+>ZE7N;h2AtKj!~0p@Y-L)I@om>u{6{{Q*TXxs#uV8(rw0A((j!xeX?@6Vk~B*g0S1HY}w=OL`!Qvsosa!-}(*otcEhPEGEkNyR^Y!cFd}m7Q!+ZS3@NLJPT@U&|X_=+ZDOX2+;ETBnS%q4b3#<v7eiJ%aI90^@BR7*z<ZXjkx}g_k3EqTpV%Y>Cg8(Fc4tj)5h51!DsfdzbwS0bY>+')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_number_of_substrings(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
