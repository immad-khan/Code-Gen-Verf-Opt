
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import magic_square_test as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E8QEuBX47FoBcG7h2Fkr#96YL^6LH~AwVt>AFPvF1(w!@Z%4op@wDNC`EDDHmPT92YAi4-X+&p(qS`JO$ehd)2^p0p*94G;j@4+t!P+ykkA+#&D)Bm=SrQXsGbvIJ5Cfwsq8KVsIC1~?j!-qhFz!!|HjlVjUQATVrG1(O8KJ5y4QLbASBgL66#QT9qSD+JakbJLHw8>-m;-S793itTRz1QnlN4uBx3<7htt`E%enwq>Y0N@|mSh^JqMqy<W%iQSpw-}ib-y*iFBK)zzzH``d=3oDJfFuMwE)GHn3$WPKs-EfDQq_z>gEYSyGGgkLcu%B)xX-_3Suk{Q(pTL5rs6s~i8F|?`v>h%PIrO+2+FjFoYni*+x0V)RrLE3+0qqQQnW#3YG;v?l@lBOZZu{ojx8k&IWLp+ky2Cl|xH7C)fkQKAC`M6|wA6Tu{xeQgjg-We+W?11yR-q!BNoUe9Jb6*$aw4qr6maxpX4A@M%1KJFgDG#`?OmX8lSkkaiHwPWT}(&(<^neMn#tJXm;xme1l|SuDREQV^hlFmWC2<oY4nRGuvV~3Dw=z%<@uzgO2sJfhiH%Ctj)xMOJ^>HG|Y9!Rv`_>`b5_A$-#99F!A-A9~LGPzMu_=-y%vZ)LQof7<zKIA1D^pe2?R1v|D1d*wDj^~Wu4&xAITUS8XnCg0#AH!xb@N}FSB09#-xjhbw4j<kqato26MI+SC&<{!1IWN6skoE~lukP`J87fvXMWVmE30dQ=4G@S|*>CR<6)Xt8@Zb@{xyDdPSRi*X61;8O!w^mjhN-o`Um7`X3^r-)QA|KnPwBJMNKNcpW43NU>*-*)_YLhp}C6Med7X$|Zq`HJzEthoK4pkpXBh?<`Z?AU2YMp3&d9C+{^P$@N(ebtJwD+U#9Adc{EdU*r?~%o!P<i><lvG;5#I8}V^*4>Gm)?kS28U!~b!}CykUP=7cDtz_cit%T2+9oT`V&!`T6n`czgVA$2=)5C2ljG)wGn!#zXU39Frm%ig_-(W(J;RlIxWp0?O1xq63xq_>^O@kT;CXr^ulhMSLn9TZ~EhHVIIA#X9E_LL_f~@4)bG?3ZL|Tyqwsk9-|Wi^~&U>iJ|4ZH&jjQ&77)P%o0^I<ILcl3*hhwDdZl^!J^Cv)%k3O^Pya-Mm81*f&eVzF16Lp3^EtK-R>WNH*pj')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_magic_square_test(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
