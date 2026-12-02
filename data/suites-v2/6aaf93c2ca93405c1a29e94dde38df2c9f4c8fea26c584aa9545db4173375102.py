
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_integer as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|e+%Z?I36a~6z27!T@aT0^ksfn6soSt-bSJSX#VOY3eqj3)_H>e9Wk@%&|&v>i)QRmhaxaiE(<G#*0_ZAO-Tdmf+;Gs=__R)_&KfiwewpvvihqnA&|G)3bG*fxAKD5@&Q75+h`;JWPB8+7M%ZOG9ZghnZ5{#oXryXH8`a;BMlCZsyGTE%Gk9e!{nO#S>#e9)0VMC^yZKl8?U(Sj-yO7<h94^Q^O4F_bTH96lp6+9fi+N#}V_gz`DSa7z*6z$4q`1`)!onEoLbgyzAn>>sFLdAn@}4=RkMcSMFK{44eE`AFP1y~=_Mm3~O98R-#<Am>uI3!8p7DC0yY7?(T><4m9K&7BEgW7@g^)WdHlUTgInY70F$N;%3!vs2z3ID-#|cp9a5rXHDF&9}>N&I(Dqf#Lf!B?r3Ka+YX<dgCkd-w6YrFg0m}dX6y&~JJGOl<AAKfMA_lgiHFKK9`qo9yq?kK2ytmUdyN{V&5X{bG>kGPszc68z;LoP*KeFOp-F}Uo#%Q&st#RJrnG6J6}XJ3A;cl+PFPe3GeIr73{V$_H#<>~5zpodNAndw?Ay-zApiqD{MLE2^H(m9AH@u_EME|g;de2uCuHC5vvbWwBIX1=?(1skiE6s1BU)=aX|WjsR$gT!KPcb^)*k46k7o4bKRecfrfoKXCcsX>jrK^uGW%KGrm37+~h%>k8oqL)IQjZOH*G_AM&9eqZ^c^0P@rP4v}X~t-|ELb~Ey=6Eob}-JcVJTre(1->u`<}OCC{?L_PWz>->TOJNCTVP`)ZbGR%qeC#y>(&n$%*HAqbYcl)3%IypF`Xi6?*kpIQD3qJ;wB+8E|Iuu_@Qvy084S&Zmy#!)jbA-6PvK)krxm5j|{h*3<~V^KP{03EN9W&U-TW@Nox|G;82t7|ZPVFo&OR(bo9^^AbT{pFn+5PPDR7_)vR|;j5W*A_uK`&u9vyZj67{MlZw')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_integer(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
