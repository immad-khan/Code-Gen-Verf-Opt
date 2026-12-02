
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_product_even as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}42ZEmYT45UCHK@}*eP?aO}A~`|-y-PfC-JXCuR86y6Vawhb)BbV7vg^<Btois~Rn=Sb@$~rl*F40U{;hQq>GA!xy=)(1N$X3q{aahJqm~^>++_VAhk$su+tfg|*Ci{5V%u7!m(Qg@+Onb{o$8Y~5#O?@ERIPGrM8@&ulxPJ%;`}CGCFUT*UxmoYRl{QwB8s8QL^V~$Ft3r-O-g9SjHr#vP7zF+H$dg45+;+a_d?aQFk<@TQ}hIY`47<j{sg4i%MBq9D)G^`(5+-pYs8P>tb%JBIaC*o3-o|4MrOZ%N=Os6llzeWc!7bK0i8pTK^DvDBQLx+D`dGYgCi;j*&gk>pur<jyr3#mFPjrda*Z0!W}>`>j>7gD4-SV$Tw|8SFxe=2yi5&%p=RsWE^q8aHUiXj!}(9ldiZAEUamJ?<-dftEhLA5mEsHtSg=b;yBQfDdjcR8=c*8PU0e#n{qGfBj=l51y|x=%vC_8YdpOH#xktaFF^>9=umKp96?v21&eEA2EC9YsBeIsD1q1;%Yn$20o}3!M2GEtW<V3w1!U0Pb*Rah${3fHKxlph@8~kuVdXD1(w;k)iF4ote1P~`pzcuT05?fS=CW>RxB`uiI*lbXWW)G=0Lp(@2)KmmHkW%_s}c+jih?t61fW16rh3IPnv=j(+RLF|UIPe8Y_ic(p0@)C!%FfQB8=$|EZbn4S`Me6PNLUfG<wiNt}7X70;Wcd10d;e*#ni}YX?z@W8{uF;)dTz9<Q4%q#Pj>fc|7(#>`?rKOD|LlXuqDeS)9mCHoR|Umk8w19z0d(YBQXp}-%3u(npT#%$bRaZv2ADGFV0js)4vd$iHBE6e5VX!DCkU>R3jAVaB_nmIA&Ua5!QpgbDM')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_product_even(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
