
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import wind_chill as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@rziSjx5Z=9w5@HgIEGbe2Vxc5h2o^y!>-|`aVqsWNEVQsV*YZ_1lG48*3by_Y{sp3-#-tUZHdYVu2j;xw?$C8-#(g(C^U{1-ChyIB^L;b#_VOSI&P02S@{fH8umo_rg!F&dOh6<Cm}6l(1uzM4oQDIrG6P>TES&ek5_XEB$e)!^3*+hhI}1|;ue3v!J9N1loZwsqHc}-KE=KG$=Kd{n)BTb|VR)Bx@Ce>;F#pNIS!!Z+8DWhvNHaStPiYO()TmQObVC9x%HEMn{)^M@dkIk^7!DdTj3o=H6iKqnJ&PS3ZanGw7j&(K<C<}Gf=X`c1jFxmI|pHP<uYrhyV?7a4A(aj_hIkw8V6nx#<#Y=O-|2$XeM?=63(}Q!W&NEFsz^*3AbzqTE8btd&Yg$>HmW1PiY4Lsj@s)miPU+V+Zp}XjGyZ$(_;K{Ah1Hc)H0HHRl3JbO>;T->QTh`*52p3Vh50z=}$yC=g*S^w3+H#8C6!-GBUP`BtmNJYHs{yIWgp$?Vx{iTkik<(^(D3_}a~R~{bv-E&sh2_*(3v47NrBeYa|>iMC4!U7r3z3NJi)FX?ErlHi|UsCTH8HH={M6QJ%#_=3Efm@tt=638APd4&18aYO_5gvF;+hZ>GOO+eps>-d$YTzE>OY;3h^5#S!7Zr6ssq9!l@i-Iw8Mu$8%eMi+-sGd|Cb{}B=arK0q1)G7e>dRO{G02FFfg;zffNIcPSon*v~*ZF%jyr!p??!Uzg_=$<9Rs=)kxU8{8rB`Pe<9JrVR@c!BhPG-1q)uQlu~2p(OafrG^}E%yc1=Z$TzaME?jfC4%yHybjfec@zl#^!tfh{ttvEg-Q')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_wind_chill(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
