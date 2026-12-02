
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import unique_Element as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZ%XNc53?vwX;~!OUNF%Nwx3rLx+jRwW5yN|CpTvxite1-tSoGPEG}`s!x2meI-Q(l==V$j6<MiLXeu?kfYq5E~8kfcU^zOENu@~>h+1mWyUVQc`9B{EXEUHJj*iNFG#9?wXJ&x1kI6qE)#v{?E4uNp`rwc{@9C6*Q1p=}4ne&36jP&ayoVG!z$wJ6Tvph05y++hR7cg>;8VLc*wo}Am+Xw)*V|#LL=gjm`IA)$z#dk8X@0DGmZR`dHm?&UqVS#r=i>9L{3aBO%(1(ps+GS#_q%*010a;6gGjHt5EDZsO4)Qazx<XT+UI*qFfZGEo)K0^)3fjqTaaEmwifl^*gTqX$&7uq)iZ0sN?4lG<?^9*(9HFDalH-l`NtoyCVu>)`oAY2h#TQ_y6l=nqnr!cxyE4QgL}e#6+_H{T*wIO683vFda}Ha=wkso2V`|bX*G>i~1yJ;}84Fz+oM+1cysOud*f$TS5oM{Z)=|sE#ETU{%x+HMQ@V=j3jBvj*1>9#rbNkVr8&oDLG3v1+5-s!m92`}EZZXsQ%*m}<<90P=iov{nEwBjjU3SF(GW%qZI-2-3iE`jW<dvnV9}wpsV+dkfTDDeuL+So+6Lm4wnBQenOyFuXU2tb-ZBGIJrb|y`t_)6CeDgQ&2b+^h_Sx$wu~wnFq<7MH%KE=-@fsH^v3y-k))03EG|;3_nCA2pjI#`9>c&e20F?wvMrze8O<@r86jV!hh9c)b1Aq~_P`+;GEN3@Tq4Z#0!<se{Lib~=l>9cnPWL~bZtm<j@xbzY%<tw-Z&BL?QW@oCDttky6nd2_>KfdI|$*_NdL~CFKNqd4@kudS;VuWIx}05h+x0nJm@&6Sf$&vl!5ImVbg*A0Zj`KG5')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_unique_Element(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
