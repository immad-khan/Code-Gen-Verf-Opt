
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_of_nth as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*y>1jS5Z;ixO9(<j%3j0+T!VBq9THVaB!sAFQXs@N6z-^ysOWgWJb_<;+#Ns1jji?W+T-!qYwsqFlb!Yac|MP4ym$M#s;U>Kw~vm0KAbj#oWrny;mpuZV1WOGnJmv?cnrfO4Ddq0<FzAFs9^?!5h*T!Y1X{eG$m5KsNoST5l?ZEMw(*Mv_)f}daG%`E}y`#G$Nm&BIWPH;UNDVht03!plF*d(Eb8#XJ~tPyn`2ij)QVUTy;enxdK*3fG?Iv0mjIkVSkQ0NwQ-WDLb^2bywt!5}8j8ZF!%aDU!LC%F0-a(nQV+tYwz<MbudHC~vg(ZO@|N9&QP579*)<#<j>Eag##{HL_}W(@~nw!}vWnFbf3Pi)~qZe<hy<8k8$1j3<>RIgA9XL-QX`4I>Ak>*hMXDBuk{jFHJ9)oUUp>L6R}Od4uVm^Zv{)`&N2pXz;h-xyv5&1cng@n;6>{GOSZ1IpaOEv$xFt4MFHqA>B2FOp%Un`TBU=3Lc-y;(b(ChC}U_uPX3G;v0@Q)P>wSJi#aDy}yshU`7^dJ;gp@S*GZ6=DuT%U91c6Og~MtsRk3#hl9?Ul?0=1!~7%<7mmBFl_dvgVjkRzG~#<i@3W$qg6oj=CORPDp5)pt({zDXd9Y_<+L{_%%<>~YE7~f=`yNFR}g)Rn`2OC2Vsu{A(4g!>m81Xw7So)<~>_YYDMLqY2}X7VC!$8zF6vEp6<~daM~5;gQ!70t20NYnkt~&Tb&d5g-W*Gt+U{~+to!+Wasp2JsoQbvS|IgHff>shQB~bnWoi_)sahobS2CW+=hNcHCgO>>Zgib;9WMB+1TpS7{wgMtIg>-J|G8S3*>{p(PgjY74?FOY4oj3TDA`tm1KG?TuKE3&ua0dwK-Hz^2OPjGel~g^g?Usg=*5PY0u}D{sAE~9xlp%F$}6n_hXDNlUZ^Pl4mB3u-k-Mr%jGLF!@DTxc+TTY+Il^V<M9lXtQGE>A-v?0^{>gSWu>}nA*)Xq`3^1*+{jaeYhavFc>O31S-2ARKkZR;!WqrHQy>Ms|-nAMLVdt&RBu+`y?Jx)dlmjB&xdXr%#<}cx9TqJ=>F^9^fIu%b>NFr&OOOX{h`_y-}9yAxms9dEq#WcG(g<Vx!fNKix2k;Y+c70B+ij%$17t(H2%U0LUqud{gvV{sa^M0|a|X3j')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_of_nth(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
